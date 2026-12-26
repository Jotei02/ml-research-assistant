# kaggle_runs/chunks_io.py
"""Move an index between machines as its chunks (text + metadata), not its vectors.

  python -m kaggle_runs.chunks_io export --src data/chroma --out data/chunks_export.json.gz
  python -m kaggle_runs.chunks_io import --src data/chunks_export.json --dst data/chroma   (.json or .json.gz)

Parsing is CPU work (laptop); embedding is GPU work (Kaggle). The chunks are identical on
both sides, so a rebuilt index differs only by the embedder run, which retrieval_eval
checks against the known Hit@5.
"""
import argparse
import gzip
import json
from pathlib import Path

import chromadb
from chromadb.config import Settings

BATCH = 64


def export(src: str, out: str, collection: str = "ml_papers") -> int:
    col = chromadb.PersistentClient(path=src, settings=Settings(anonymized_telemetry=False)
                                    ).get_collection(collection)
    d = col.get(include=["documents", "metadatas"])
    Path(out).write_bytes(gzip.compress(json.dumps(
        {"collection": collection, "ids": d["ids"], "documents": d["documents"],
         "metadatas": d["metadatas"]}).encode()))
    return len(d["ids"])


def import_(src: str, dst: str) -> int:
    from ingestion.embedder import embed_texts
    raw = Path(src).read_bytes()
    d = json.loads(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)   # .json.gz or .json
    Path(dst).mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=dst, settings=Settings(anonymized_telemetry=False))
    col = client.get_or_create_collection(d["collection"], metadata={"hnsw:space": "cosine"})
    ids, docs, metas = d["ids"], d["documents"], d["metadatas"]
    for i in range(0, len(ids), BATCH):
        col.upsert(ids=ids[i:i + BATCH], documents=docs[i:i + BATCH], metadatas=metas[i:i + BATCH],
                   embeddings=embed_texts(docs[i:i + BATCH]))
    return col.count()


def subset(src: str, dst: str, ids_file: str, collection: str = "ml_papers") -> int:
    """Copy the chunks of the papers in ids_file (with their stored embeddings) from index src
    into a new index dst. The 28-paper indexes are built this way from the 50-paper ones:
    the chunks are identical (nested corpus), so nothing is embedded twice."""
    want = {l.split("#")[0].strip() for l in Path(ids_file).read_text().splitlines()
            if l.split("#")[0].strip()}
    s = chromadb.PersistentClient(path=src, settings=Settings(anonymized_telemetry=False)
                                  ).get_collection(collection)
    d = s.get(include=["documents", "metadatas", "embeddings"])
    keep = [i for i, m in enumerate(d["metadatas"]) if m.get("paper_id") in want]
    Path(dst).mkdir(parents=True, exist_ok=True)
    col = chromadb.PersistentClient(path=dst, settings=Settings(anonymized_telemetry=False)
                                    ).get_or_create_collection(collection, metadata={"hnsw:space": "cosine"})
    for i in range(0, len(keep), BATCH):
        b = keep[i:i + BATCH]
        col.upsert(ids=[d["ids"][j] for j in b], documents=[d["documents"][j] for j in b],
                   metadatas=[d["metadatas"][j] for j in b],
                   embeddings=[list(d["embeddings"][j]) for j in b])
    papers = {d["metadatas"][j]["paper_id"] for j in keep}
    if papers != want:
        raise SystemExit(f"subset has {len(papers)} papers, expected {len(want)}: missing {sorted(want - papers)}")
    return col.count()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["export", "import", "subset"])
    ap.add_argument("--src", required=True)
    ap.add_argument("--out")
    ap.add_argument("--dst")
    ap.add_argument("--ids", help="subset: file of paper ids to keep")
    a = ap.parse_args()
    n = (export(a.src, a.out) if a.cmd == "export" else import_(a.src, a.dst) if a.cmd == "import"
         else subset(a.src, a.dst, a.ids))
    print(n, "chunks")
