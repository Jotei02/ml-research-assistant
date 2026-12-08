# retrieval/retriever.py

from dataclasses import dataclass
from typing import Optional
import logging

import os
from sentence_transformers import CrossEncoder

from ingestion.embedder import query_collection

logger = logging.getLogger(__name__)

# ── Constants ────────────────────────────────────────────────────────────────

# "none" (default) keeps embedding order: with qwen3-embedding the MiniLM cross-encoder lowered
# Hit@5 0.714 -> 0.633. Set to "cross-encoder/ms-marco-MiniLM-L-6-v2" for the baseline.
RERANKER_MODEL_NAME = os.getenv("RERANKER_MODEL", "none")
CROSS_ENCODER_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"
SEMANTIC_TOP_K = 15   # candidates fetched from ChromaDB
RERANKED_TOP_K = int(os.getenv("TOP_K", "8"))  # chunks passed to the LLM; 8 > 5 end to end (README table 3)
MAX_PER_SECTION = 2   # parts of the same section allowed in the final set

# ── Singleton ────────────────────────────────────────────────────────────────

_reranker: Optional[CrossEncoder] = None

def _get_reranker() -> CrossEncoder:
    global _reranker
    if _reranker is None:
        logger.info(f"Loading reranker: {RERANKER_MODEL_NAME}")
        # score_pairs also filters arXiv abstracts (ARXIV_MIN_SCORE is on the ms-marco scale),
        # so a cross-encoder is still needed when local reranking is off.
        name = CROSS_ENCODER_NAME if RERANKER_MODEL_NAME == "none" else RERANKER_MODEL_NAME
        _reranker = CrossEncoder(name, max_length=512)
    return _reranker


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
# Gate threshold. Scale depends on the scorer: cosine similarity when RERANKER_MODEL=none
# (0.66 = best F1 in eval/results/qwen3emb_norerank_routing.md), cross-encoder logit otherwise (-2.8).
LOCAL_MIN_SCORE = float(os.getenv("LOCAL_MIN_SCORE", "0.66" if RERANKER_MODEL_NAME == "none" else "-2.8"))

def score_pairs(query: str, texts: list[str]) -> list[float]:
    """Raw cross-encoder logits for (query, text) pairs. Shared by local + ArXiv gating."""
    if not texts:
        return []
    return _get_reranker().predict([[query, t] for t in texts]).tolist()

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

    if not docs:
        logger.warning("No chunks returned from ChromaDB")
        return []

    if RERANKER_MODEL_NAME == "none":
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