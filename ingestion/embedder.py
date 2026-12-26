# ingestion/embedder.py

import os
from pathlib import Path
from typing import Any, Optional
import logging

import chromadb
from chromadb.config import Settings

from ingestion.chunker import Chunk
from timing import stage

logger = logging.getLogger(__name__)

# ── Constants ────────────────────────────────────────────────────────────────

# EMBED_BACKEND=ollama (qwen3-embedding, default) | st (sentence-transformers MiniLM baseline)
EMBED_BACKEND = os.getenv("EMBED_BACKEND", "ollama")   # measured: Hit@5 0.49 (st/MiniLM) -> 0.71
EMBED_MODEL_NAME = os.getenv("EMBED_MODEL",
                             "qwen3-embedding" if EMBED_BACKEND == "ollama" else "all-MiniLM-L6-v2")
OLLAMA_URL = os.getenv("OLLAMA_HOST", "http://localhost:11434")
QUERY_INSTRUCTION = ("Instruct: Given a question about physiological-signal research, "
                     "retrieve paper passages that answer it\nQuery: ")
ROOT = Path(__file__).resolve().parents[1]
CHROMA_DIR = Path(os.getenv("CHROMA_DIR", ROOT / "data" / "chroma"))
COLLECTION_NAME = os.getenv("CHROMA_COLLECTION", "ml_papers")
BATCH_SIZE = 64  # chunks per embedding call


# ── Singletons (lazy-init) ───────────────────────────────────────────────────

_embed_model: Optional[Any] = None   # SentenceTransformer, imported lazily (torch only for the st backend)
_chroma_client: Optional[chromadb.PersistentClient] = None
_collection = None


def _get_embed_model():
    global _embed_model
    if _embed_model is None:
        from sentence_transformers import SentenceTransformer
        logger.info(f"Loading embedding model: {EMBED_MODEL_NAME}")
        _embed_model = SentenceTransformer(EMBED_MODEL_NAME)
    return _embed_model


def embed_texts(texts: list[str], is_query: bool = False) -> list[list[float]]:
    """Embed with the configured backend. Queries get an instruction prefix on Ollama
    (Qwen3-Embedding is instruction-tuned for asymmetric retrieval)."""
    if EMBED_BACKEND == "ollama":
        import requests
        if is_query and EMBED_MODEL_NAME.startswith("qwen3-embedding"):
            texts = [QUERY_INSTRUCTION + t for t in texts]   # instruction-tuned; bge-m3 is not
        out = []
        for i in range(0, len(texts), 16):
            r = requests.post(f"{OLLAMA_URL}/api/embed",
                              json={"model": EMBED_MODEL_NAME, "input": texts[i:i + 16]},
                              timeout=600)
            r.raise_for_status()
            out.extend(r.json()["embeddings"])
        return out
    return _get_embed_model().encode(texts, show_progress_bar=False,
                                     normalize_embeddings=True).tolist()


def _get_collection():
    global _chroma_client, _collection
    if _collection is None:
        CHROMA_DIR.mkdir(parents=True, exist_ok=True)
        _chroma_client = chromadb.PersistentClient(
            path=str(CHROMA_DIR),
            settings=Settings(anonymized_telemetry=False),
        )
        _collection = _chroma_client.get_or_create_collection(
            name=COLLECTION_NAME,
            metadata={"hnsw:space": "cosine"},  # cosine sim for sentence-transformers
        )
        logger.info(f"ChromaDB collection '{COLLECTION_NAME}' ready at {CHROMA_DIR}")
    return _collection


# ── Core functions ───────────────────────────────────────────────────────────

def paper_exists(paper_id: str) -> bool:
    """Return True if any chunks for this paper_id are already in the DB."""
    collection = _get_collection()
    result = collection.get(
        where={"paper_id": paper_id},
        limit=1,
        include=[],  # just need to know if anything exists
    )
    return len(result["ids"]) > 0


def embed_and_store(chunks: list[Chunk], paper_id: str) -> int:
    """
    Embed chunks and store in ChromaDB.

    Args:
        chunks:   Output of chunker.chunk_paper()
        paper_id: ArXiv paper ID (e.g. '2301.07868')

    Returns:
        Number of chunks added. 0 if paper already indexed (idempotent).
    """
    if not chunks:
        logger.warning(f"No chunks to embed for paper {paper_id}")
        return 0

    if paper_exists(paper_id):
        logger.info(f"Paper {paper_id} already in DB — skipping ingestion")
        return 0

    collection = _get_collection()

    # Extract texts for embedding
    texts = [chunk.text for chunk in chunks]

    # Batch embed (SentenceTransformer handles batching internally too,
    # but explicit batching gives us progress visibility)
    all_embeddings = []
    for i in range(0, len(texts), BATCH_SIZE):
        batch = texts[i : i + BATCH_SIZE]
        embeddings = embed_texts(batch)
        all_embeddings.extend(embeddings)
        logger.debug(f"Embedded batch {i // BATCH_SIZE + 1} ({len(batch)} chunks)")

    # Build ChromaDB inputs
    ids = [f"{paper_id}_{chunk.chunk_index}" for chunk in chunks]
    metadatas = [chunk.to_chroma_dict() for chunk in chunks]

    collection.add(
        ids=ids,
        embeddings=all_embeddings,
        documents=texts,
        metadatas=metadatas,
    )

    logger.info(f"Stored {len(chunks)} chunks for paper {paper_id}")
    return len(chunks)


def query_collection(
    query_text: str,
    n_results: int = 10,
    where: Optional[dict] = None,
) -> dict:
    """
    Semantic search over ChromaDB. Returns raw Chroma result dict.

    Used by the retrieval layer (not called by the agent directly).

    Args:
        query_text: Natural language query
        n_results:  Number of chunks to retrieve (pre-reranking)
        where:      Optional Chroma metadata filter e.g. {"paper_id": "2301.07868"}

    Returns:
        Chroma result dict with keys: ids, documents, metadatas, distances
    """
    collection = _get_collection()

    with stage("embed_query"):
        query_embedding = embed_texts([query_text], is_query=True)

    kwargs = dict(
        query_embeddings=query_embedding,
        n_results=n_results,
        include=["documents", "metadatas", "distances"],
    )
    if where:
        kwargs["where"] = where

    with stage("vector_search"):
        return collection.query(**kwargs)


def list_indexed_papers() -> list[dict]:
    """
    Return one record per unique paper in the DB.
    Used by GET /papers endpoint.
    """
    collection = _get_collection()
    # Peek at all metadata; Chroma has no GROUP BY, so we deduplicate in Python
    result = collection.get(include=["metadatas"])

    seen = {}
    for meta in result["metadatas"]:
        pid = meta.get("paper_id")
        if pid and pid not in seen:
            seen[pid] = {
                "paper_id": pid,
                "title": meta.get("title", ""),
            }

    return list(seen.values())


def delete_paper(paper_id: str) -> int:
    """
    Remove all chunks for a paper_id. Useful for re-ingestion after parser fixes.
    Returns number of chunks deleted.
    """
    collection = _get_collection()
    result = collection.get(where={"paper_id": paper_id}, include=[])
    ids = result["ids"]
    if ids:
        collection.delete(ids=ids)
        logger.info(f"Deleted {len(ids)} chunks for paper {paper_id}")
    return len(ids)