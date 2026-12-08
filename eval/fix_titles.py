# eval/fix_titles.py
"""Backfill real arXiv titles into existing Chroma indexes (no re-embedding).

  python -m eval.fix_titles data/chroma data/chroma_qwen3emb
"""
import sys

import chromadb
from chromadb.config import Settings

from ingestion.metadata import arxiv_titles

for path in sys.argv[1:]:
    col = chromadb.PersistentClient(path=path, settings=Settings(anonymized_telemetry=False)
                                    ).get_collection("ml_papers")
    res = col.get(include=["metadatas"])
    titles = arxiv_titles(sorted({m["paper_id"] for m in res["metadatas"]}))
    metas = [{**m, "title": titles.get(m["paper_id"], m.get("title", ""))} for m in res["metadatas"]]
    for i in range(0, len(metas), 200):
        col.update(ids=res["ids"][i:i + 200], metadatas=metas[i:i + 200])
    print(f"{path}: {len(titles)} titles fixed over {len(metas)} chunks")
