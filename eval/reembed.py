# eval/reembed.py
"""
Copy every chunk (text + metadata) from one Chroma index into a new one, re-embedding
with the embedder selected by EMBED_BACKEND / EMBED_MODEL. No PDF re-parsing, and the
chunks are identical, so an embedder comparison changes exactly one thing.

  EMBED_BACKEND=ollama python -m eval.reembed --src data/chroma --dst data/chroma_qwen3emb
"""

import argparse
from pathlib import Path

import chromadb
from chromadb.config import Settings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default="data/chroma")
    ap.add_argument("--dst", required=True)
    ap.add_argument("--collection", default="ml_papers")
    args = ap.parse_args()

    from ingestion.embedder import embed_texts, EMBED_MODEL_NAME
    src = chromadb.PersistentClient(path=args.src, settings=Settings(anonymized_telemetry=False))
    res = src.get_collection(args.collection).get(include=["documents", "metadatas"])
    Path(args.dst).mkdir(parents=True, exist_ok=True)
    dst = chromadb.PersistentClient(path=args.dst, settings=Settings(anonymized_telemetry=False))
    col = dst.get_or_create_collection(args.collection, metadata={"hnsw:space": "cosine"})
    ids, docs, metas = res["ids"], res["documents"], res["metadatas"]
    print(f"re-embedding {len(ids)} chunks with {EMBED_MODEL_NAME}")
    for i in range(0, len(ids), 64):
        col.add(ids=ids[i:i + 64], documents=docs[i:i + 64], metadatas=metas[i:i + 64],
                embeddings=embed_texts(docs[i:i + 64]))
        print(f"  {min(i + 64, len(ids))}/{len(ids)}")
    print("done")


if __name__ == "__main__":
    main()
