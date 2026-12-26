# agent/tools.py

import logging


import arxiv
from langchain_core.tools import tool

from ingestion import ingest_paper
from ingestion.fetcher import extract_paper_id, safe_id
from ingestion.embedder import paper_exists
# from retrieval.retriever import retrieve, format_context
from retrieval.retriever import (retrieve, format_context, LOCAL_MIN_SCORE, score_abstracts,
                                 GATE, llm_answerable)
import os
from contextvars import ContextVar

from timing import stage

logger = logging.getLogger(__name__)

ARXIV_MAX_RESULTS = 5
ABSTRACT_PREVIEW_CHARS = 500


# ── Tool 1: local RAG ────────────────────────────────────────────────────────

@tool
def search_local_papers(query: str) -> str:
    """Search the local knowledge base of indexed research papers (physiological
    signals, blood pressure estimation, PTT/PAT, ECG/PPG/BCG, etc.).
    Always call this FIRST for any research question. Returns numbered excerpts
    with paper title and section, or a message saying nothing relevant was found.
    Use a short, specific query of 2-6 technical terms."""
    
    chunks = retrieve(query)                       # min_score=None: keep scores visible
    if GATE == "llm":
        relevant = chunks if (chunks and llm_answerable(query, chunks)) else []
    else:
        relevant = [c for c in chunks if c.rerank_score >= LOCAL_MIN_SCORE]

    if not relevant:
        best = f"{chunks[0].rerank_score:.1f}" if chunks else "n/a"
        return (f"No relevant local results for '{query}' (best relevance score {best}). "
                "The local knowledge base likely doesn't cover this. Try search_arxiv.")

    return format_context(relevant) + (
        "\n\n[Note to assistant: if these excerpts don't fully answer the user's "
        "question, call search_arxiv now instead of describing what you would do.]"
    )


# ── Tool 2: ArXiv discovery ──────────────────────────────────────────────────

CATS = ["eess.SP", "physics.med-ph", "q-bio.QM", "cs.LG", "stat.ML"]
CAT_CLAUSE = "(" + " OR ".join(f"cat:{c}" for c in CATS) + ")"

ARXIV_MIN_SCORE = float(os.getenv("ARXIV_MIN_SCORE", "0.0"))  # relevant abstracts scored ~8 in your runs

def _tiers(q: str) -> list[tuple[str, int]]:
    """(query, max_results) from strict to loose. Looser tiers fetch more because
    the cross-encoder gate filters junk afterwards."""
    q = q.strip().replace('"', "")
    words = [w for w in q.split() if len(w) > 2]
    and_words = " AND ".join(f"all:{w}" for w in words)
    or_words = " OR ".join(f"all:{w}" for w in words)
    return [
        (f'(ti:"{q}" OR abs:"{q}") AND {CAT_CLAUSE}', 5),   # exact phrase, in-domain
        (f'({and_words}) AND {CAT_CLAUSE}', 5),             # all words, in-domain
        (f'({or_words}) AND {CAT_CLAUSE}', 15),             # any word, in-domain
        (f'({or_words})', 15),                              # any word, any category
    ]


def run_arxiv_search(q: str):
    """Try tiers from strict to loose. Returns (kept, best_score), where kept is a
    list of (score, result) at or above ARXIV_MIN_SCORE, sorted best-first."""
    client = arxiv.Client()
    best = None
    for query, n in _tiers(q):
        results = list(client.results(
            arxiv.Search(query=query, max_results=n,
                         sort_by=arxiv.SortCriterion.Relevance)))
        if not results:
            continue
        texts = [f"{r.title}. {' '.join(r.summary.split())}" for r in results]
        scores = score_abstracts(q, texts)
        ranked = sorted(zip(scores, results), key=lambda x: x[0], reverse=True)
        for s, r in ranked[:5]:
            logger.info("arxiv score %.2f  %s", s, r.title[:80])
        best = ranked[0][0] if best is None else max(best, ranked[0][0])
        kept = [(s, r) for s, r in ranked if s >= ARXIV_MIN_SCORE]
        if kept:
            return kept[:ARXIV_MAX_RESULTS], best
    return [], best


@tool
def search_arxiv(query: str) -> str:
    """Search ArXiv for papers NOT necessarily in the local knowledge base.

    Use this when the local search returns nothing useful, or when the user
    asks for new, recent, or additional papers on a topic. Returns titles,
    short abstracts, and URLs. To make a found paper answerable, pass its URL
    to add_paper_to_db.
    """
    try:
        with stage("arxiv_search"):
            kept, best = run_arxiv_search(query)
    except Exception as e:
        logger.exception("ArXiv search failed")
        return f"ArXiv search failed: {e}"

    if not kept:
        b = f"{best:.1f}" if best is not None else "no results"
        return (f"No relevant ArXiv results for '{query}' (best relevance score {b}). "
                "Reformulate with different domain synonyms and retry.")

    lines = []
    for i, (s, r) in enumerate(kept, 1):
        abstract = " ".join(r.summary.split())[:ABSTRACT_PREVIEW_CHARS]
        try:
            indexed = "yes" if paper_exists(extract_paper_id(r.entry_id)) else "no"
        except ValueError:
            indexed = "unknown"
        lines.append(
            f"[{i}] {r.title} ({r.published.year})\n"
            f"URL: {r.entry_id}\n"
            f"Already indexed: {indexed}\n"
            f"Abstract: {abstract}..."
        )
    return "\n\n".join(lines)

# ── Auto-fetch (basic, not part of the study) ────────────────────────────────
# When the local index has nothing relevant, fetch the best arXiv match, add it, and answer
# from it. AUTO_FETCH=0 turns it off; every eval script forces 0 so the benchmark index
# never changes during a run. AUTO_FETCH_MIN_SCORE is on the ms-marco cross-encoder scale
# (relevant abstracts scored ~8 in earlier runs; unrelated ones are negative).
AUTO_FETCH = os.getenv("AUTO_FETCH", "1") == "1"
AUTO_FETCH_MIN_SCORE = float(os.getenv("AUTO_FETCH_MIN_SCORE", "5.0"))


def auto_fetch(query: str) -> dict | None:
    """Ingest the best arXiv match for query if it clears AUTO_FETCH_MIN_SCORE.
    Returns {paper_id, title, score} for a newly added paper, else None (also on any error)."""
    if not AUTO_FETCH:
        return None
    try:
        with stage("auto_fetch_search"):
            kept, _ = run_arxiv_search(query)
        if not kept or kept[0][0] < AUTO_FETCH_MIN_SCORE:
            return None
        score, top = kept[0]
        with stage("auto_fetch_ingest"):
            res = ingest_paper(top.entry_id)
        if res["status"] != "new" or not res["chunks_added"]:
            return None
        return {"paper_id": res["paper_id"], "title": res["title"] or top.title,
                "score": round(float(score), 2)}
    except Exception:  # noqa: BLE001  auto-fetch is best effort; the decline path still works
        logger.exception("auto-fetch failed")
        return None


# ── Tool 3: dynamic ingestion ────────────────────────────────────────────────
ALLOW_INGEST: ContextVar[bool] = ContextVar("allow_ingest", default=False)

@tool
def add_paper_to_db(arxiv_url: str) -> str:
    """Download an ArXiv paper and add it to the local knowledge base.

    Takes an ArXiv URL (abs or pdf) or a bare paper ID like '2301.07868'.
    Use after search_arxiv when the user wants a paper added, or when a
    relevant paper is missing from the local knowledge base. After it
    succeeds, call search_local_papers again to answer from the new paper.
    """ 
    if not ALLOW_INGEST.get():
        return ("Not added: the user has not asked to add papers to the knowledge base. "
                "Present the paper (title, URL, why it is relevant) and ask whether "
                "they want it added.")
    try:
        result = ingest_paper(arxiv_url)
    except ValueError as e:
        return f"Could not parse that ArXiv URL: {e}"
    except Exception as e:
        logger.exception("Ingestion failed")
        return f"Failed to add paper: {e}"

    if result["status"] == "already_indexed":
        return f"Paper {result['paper_id']} is already in the knowledge base; no need to add it."
    if result["chunks_added"] == 0:
        return f"Paper {result['paper_id']} was downloaded but produced no chunks; parsing likely failed."
    return f"Added '{result['title']}' ({result['paper_id']}) with {result['chunks_added']} chunks."


TOOLS = [search_local_papers, search_arxiv, add_paper_to_db]