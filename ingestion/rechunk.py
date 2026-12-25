# ingestion/rechunk.py
"""Re-chunk the papers in data/papers into a chunk export, without embedding.

  python -m ingestion.rechunk --out data/chunks_tables.json.gz              # table-aware
  python -m ingestion.rechunk --out data/chunks_control.json.gz --no-tables # same parse, old chunking

Parsing is CPU work done here; embedding is GPU work done on Kaggle from the export
(kaggle_runs/chunks_io.py import). The parse of each PDF is cached in data/parsed/<id>.json,
so a chunker change re-runs in seconds. Titles come from the current index (real arXiv
titles, fixed 2026-12-06), so no network is needed.

--no-tables builds the control from the SAME parse: comparing control vs table-aware
changes one thing, while control vs the Nov-22 index measures parser drift.
"""
import argparse
import gzip
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPERS = ROOT / "data" / "papers"
CACHE = ROOT / "data" / "parsed"


def parse_cached(pdf: Path) -> dict:
    out = CACHE / f"{pdf.stem}.json"
    if out.exists():
        return json.loads(out.read_text())
    from ingestion.parser import parse_paper
    p = parse_paper(pdf)
    d = {"paper_id": pdf.stem, "title": p.title, "abstract": p.abstract, "full_text": p.full_text}
    CACHE.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(d))
    return d


def titles_from_index(src: Path) -> dict:
    if not src.exists():
        return {}
    d = json.loads(gzip.decompress(src.read_bytes()))
    return {m["paper_id"]: m["title"] for m in d["metadatas"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--no-tables", action="store_true")
    ap.add_argument("--titles-from", default=str(ROOT / "data" / "chunks_export.json.gz"))
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--ids", help="file with one arXiv id per line (default: every PDF)")
    a = ap.parse_args()

    from ingestion.chunker import chunk_paper
    from ingestion.fetcher import safe_id
    pdfs = sorted(PAPERS.glob("*.pdf"))
    if a.ids:
        want = {safe_id(l.split("#")[0].strip()) for l in Path(a.ids).read_text().splitlines()
                if l.split("#")[0].strip()}
        pdfs = [p for p in pdfs if p.stem in want]
    with ProcessPoolExecutor(a.workers) as ex:
        parsed = list(ex.map(parse_cached, pdfs))

    titles = titles_from_index(Path(a.titles_from))
    missing = [d["paper_id"] for d in parsed if d["paper_id"] not in titles]
    if missing:   # papers added after the index was built (corpus v2): real arXiv titles
        from ingestion.metadata import arxiv_titles
        titles.update(arxiv_titles(missing))
    ids, docs, metas = [], [], []
    for d in parsed:
        pid = d["paper_id"]
        for c in chunk_paper(d["full_text"], pid, titles.get(pid) or d["title"], d["abstract"],
                             tables=not a.no_tables):
            ids.append(f"{pid}_{c.chunk_index}")
            docs.append(c.text)
            metas.append(c.to_chroma_dict())
    Path(a.out).write_bytes(gzip.compress(json.dumps(
        {"collection": "ml_papers", "ids": ids, "documents": docs, "metadatas": metas}).encode()))
    n_tab = sum(m.get("kind") == "table" for m in metas)
    print(f"{len(parsed)} papers -> {len(ids)} chunks ({n_tab} table chunks) -> {a.out}")


if __name__ == "__main__":
    main()
