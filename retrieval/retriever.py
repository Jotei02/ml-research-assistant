# retrieval/retriever.py

from dataclasses import dataclass
from typing import Optional
import logging

import os
from typing import Any

from ingestion.embedder import query_collection

logger = logging.getLogger(__name__)

# ── Constants ────────────────────────────────────────────────────────────────

# Default = the best measured config (eval/results/phaseD_summary.md): hybrid search plus a
# strong reranker, Hit@5 0.735 -> 0.888. The small ms-marco cross-encoder lowers Hit@5 instead.
# RERANKER_MODEL=none turns reranking off (and search back to dense): the previous default.
RERANKER_MODEL_NAME = os.getenv("RERANKER_MODEL", "BAAI/bge-reranker-v2-m3")
# arXiv abstracts are always scored by this small model, whatever reranks the local chunks:
# ARXIV_MIN_SCORE and AUTO_FETCH_MIN_SCORE are on its logit scale (bge scores are 0-1).
ABSTRACT_SCORER_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"
SEMANTIC_TOP_K = 15   # candidates fetched from ChromaDB
RERANKED_TOP_K = int(os.getenv("TOP_K", "8"))  # chunks passed to the LLM; 8 > 5 end to end (README table 3)
MAX_PER_SECTION = int(os.getenv("MAX_PER_SECTION", "2"))  # parts of one section in the final set (99 = off)
# "dense" | "hybrid": dense top-15 and BM25 top-15 fused by reciprocal rank (RRF).
# Without a reranker, hybrid candidates carry RRF scores (about 0.03), which no gate threshold
# is calibrated for, so the default is dense in that case.
SEARCH = os.getenv("SEARCH", "dense" if RERANKER_MODEL_NAME == "none" else "hybrid")

# ── Singleton ────────────────────────────────────────────────────────────────

_cross_encoders: dict[str, Any] = {}   # name -> CrossEncoder

def _load_cross_encoder(name: str, **kwargs):
    from sentence_transformers import CrossEncoder   # lazy: slow import, not needed for indexing
    logger.info(f"Loading cross-encoder: {name}")
    return CrossEncoder(name, max_length=512, **kwargs)


def _get_cross_encoder(name: str):
    if name not in _cross_encoders:
        _cross_encoders[name] = _load_cross_encoder(name)
    return _cross_encoders[name]


# ── Data model ───────────────────────────────────────────────────────────────

@dataclass
class RetrievedChunk:
    text: str
    paper_id: str
    title: str
    section: str
    chunk_index: int
    semantic_distance: float   # from ChromaDB (lower = better)
    rerank_score: float        # from cross-encoder (higher = better)


# ── Core ─────────────────────────────────────────────────────────────────────
# Gate threshold. The scale depends on the scorer, so each has its own best-F1 value:
# bge 0-1 score (E_routing_t50_routing.md; the same at 28 papers), cosine similarity with no
# reranker (qwen3emb_norerank_routing.md), ms-marco logit. Any other reranker needs LOCAL_MIN_SCORE.
_GATE_DEFAULTS = {"BAAI/bge-reranker-v2-m3": "0.6322", "none": "0.66"}
LOCAL_MIN_SCORE = float(os.getenv("LOCAL_MIN_SCORE", _GATE_DEFAULTS.get(RERANKER_MODEL_NAME, "-2.8")))

def score_pairs(query: str, texts: list[str], model: str = RERANKER_MODEL_NAME) -> list[float]:
    """Cross-encoder scores for (query, text) pairs. The scale depends on the model."""
    if not texts:
        return []
    pairs = [[query, t] for t in texts]
    try:
        return _get_cross_encoder(model).predict(pairs).tolist()
    except RuntimeError as e:   # CUDA OOM next to a large Ollama model: fall back to CPU once
        if "out of memory" not in str(e).lower():
            raise
        logger.warning("reranker out of GPU memory; moving it to CPU")
        _cross_encoders[model] = _load_cross_encoder(model, device="cpu")
        return _cross_encoders[model].predict(pairs).tolist()


def score_abstracts(query: str, texts: list[str]) -> list[float]:
    """Scores for arXiv abstracts, on the scale ARXIV_MIN_SCORE and AUTO_FETCH_MIN_SCORE use."""
    return score_pairs(query, texts, model=ABSTRACT_SCORER_NAME)


_bm25_cache: dict = {}

def _bm25_for_collection():
    """(BM25, ids, docs, metas) for the collection query_collection uses; built once."""
    from ingestion import embedder
    key = (str(embedder.CHROMA_DIR), embedder.COLLECTION_NAME)
    if key not in _bm25_cache:
        from retrieval.bm25 import BM25
        got = embedder._get_collection().get(include=["documents", "metadatas"])
        _bm25_cache.clear()
        _bm25_cache[key] = (BM25(got["documents"]), got["ids"], got["documents"], got["metadatas"])
    return _bm25_cache[key]


def _hybrid(query: str, raw: dict, n: int):
    """Fuse dense and BM25 rankings (RRF); returns the top n as docs/metas/distances/scores.
    BM25-only hits have no embedding distance: reported as 1.0 (cosine similarity 0)."""
    from retrieval.bm25 import rrf
    bm, ids, all_docs, all_metas = _bm25_for_collection()
    by_id = {i: (d, m, None) for i, d, m in zip(ids, all_docs, all_metas)}
    for i, d, m, dist in zip(raw["ids"][0], raw["documents"][0], raw["metadatas"][0], raw["distances"][0]):
        by_id[i] = (d, m, dist)
    dense_ids = raw["ids"][0]
    bm_ids = [ids[j] for j in bm.top(query, n)]
    fused = rrf([dense_ids, bm_ids])[:n]
    k = 60
    score = {i: sum(1.0 / (k + r.index(i) + 1) for r in (dense_ids, bm_ids) if i in r) for i in fused}
    docs = [by_id[i][0] for i in fused]
    metas = [by_id[i][1] for i in fused]
    dists = [by_id[i][2] if by_id[i][2] is not None else 1.0 for i in fused]
    return docs, metas, dists, [score[i] for i in fused]


import re
_PART_RE = re.compile(r"\s*\(part \d+\)\s*$")

def _base_section(section: str) -> str:
    return _PART_RE.sub("", section)

def retrieve(
    query: str,
    top_k: int = RERANKED_TOP_K,
    semantic_k: int = SEMANTIC_TOP_K,
    where: Optional[dict] = None,
    min_score: Optional[float] = None,   # None = no filtering (calibration, debugging)
) -> list[RetrievedChunk]:
    raw = query_collection(query, n_results=semantic_k, where=where)

    docs      = raw["documents"][0]
    metadatas = raw["metadatas"][0]
    distances = raw["distances"][0]
    rrf_scores = None
    if SEARCH == "hybrid" and where is None:
        docs, metadatas, distances, rrf_scores = _hybrid(query, raw, semantic_k)

    if not docs:
        logger.warning("No chunks returned from ChromaDB")
        return []

    if RERANKER_MODEL_NAME == "none" and rrf_scores is not None:
        scores = rrf_scores                    # keep fused order
    elif RERANKER_MODEL_NAME == "none":
        scores = [1.0 - d for d in distances]  # cosine similarity; keep embedding order
    else:
        scores = score_pairs(query, docs)

    candidates = [
        RetrievedChunk(
            text=doc,
            paper_id=meta.get("paper_id", ""),
            title=meta.get("title", ""),
            section=meta.get("section", ""),
            chunk_index=meta.get("chunk_index", -1),
            semantic_distance=dist,
            rerank_score=score,
        )
        for doc, meta, dist, score in zip(docs, metadatas, distances, scores)
    ]

    candidates.sort(key=lambda c: c.rerank_score, reverse=True)
    if min_score is not None:
        candidates = [c for c in candidates if c.rerank_score >= min_score]
        
    picked, per_section = [], {}
    for c in candidates:
        key = (c.paper_id, _base_section(c.section))
        if per_section.get(key, 0) >= MAX_PER_SECTION:
            continue
        per_section[key] = per_section.get(key, 0) + 1
        picked.append(c)
        if len(picked) == top_k:
            break
    return picked


# ── LLM answerability gate ───────────────────────────────────────────────────
# A cross-encoder score measures topical match, not whether the excerpts answer the
# question. GATE=llm asks the local LLM that question directly.
GATE = os.getenv("GATE", "score")            # "score" | "llm"

_GATE_PROMPT = """Question: {q}

Excerpts from a local paper collection:
{ctx}

Do these excerpts contain information that answers the question, fully or in a
substantial part? A topical overlap alone is not enough.
Reply with JSON only: {{"answerable": 0 or 1}}"""


def llm_answerable(query: str, chunks: list["RetrievedChunk"]) -> bool:
    import json, requests
    ctx = "\n\n".join(f"[{i}] {c.text[:1200]}" for i, c in enumerate(chunks, 1))
    model = os.getenv("GATE_MODEL", os.getenv("OLLAMA_MODEL", "qwen3.6:27b"))
    body = {"model": model, "stream": False, "format": "json", "options": {"temperature": 0},
            "messages": [{"role": "user", "content": _GATE_PROMPT.format(q=query, ctx=ctx)}]}
    if "qwen3" in model:
        body["think"] = False
    r = requests.post(f"{os.getenv('OLLAMA_HOST', 'http://localhost:11434')}/api/chat",
                      json=body, timeout=600)
    try:
        return bool(json.loads(r.json()["message"]["content"]).get("answerable"))
    except Exception:  # noqa: BLE001  fail open: keep the local results
        return True


def format_context(chunks: list[RetrievedChunk]) -> str:
    """
    Format retrieved chunks into a single context string for the LLM prompt.
    Each chunk is labelled with its source paper and section.
    """
    parts = []
    for i, chunk in enumerate(chunks, 1):
        parts.append(
            f"[{i}] {chunk.title} (arXiv:{chunk.paper_id}) — {chunk.section}\n{chunk.text}"
        )
    return "\n\n---\n\n".join(parts)