#!/usr/bin/env python
"""
Seed / maintain the knowledge base. Run from the repo root.

  python seed.py                         ingest the 50 papers (corpus_v1.txt + corpus_v2.txt) not indexed yet
  python seed.py --core                  only the original 28 (corpus_v1.txt)
  python seed.py --list                  show what is indexed
  python seed.py --delete 2301.07868     remove a paper's chunks (add --delete-pdf to remove its PDF too)

Safe to re-run: indexed papers are skipped, and one bad paper never stops the rest.
"""
import argparse
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CORE = ROOT / "data" / "corpus_v1.txt"    # the original 28
ADDED = ROOT / "data" / "corpus_v2.txt"   # 22 more; the index with both contains the 28-paper one


def read_ids(path: Path) -> list[str]:
    from ingestion.fetcher import extract_paper_id
    ids = []
    for line in path.read_text().splitlines():
        tok = line.split("#", 1)[0].strip()
        if not tok:
            continue
        pid = extract_paper_id(tok.split()[0])
        if pid not in ids:
            ids.append(pid)
    return ids


def ingest(pid: str, tries: int = 2) -> dict:
    from ingestion import ingest_paper
    from ingestion.fetcher import PAPERS_DIR, safe_id, looks_like_pdf
    pdf = PAPERS_DIR / f"{safe_id(pid)}.pdf"
    err = None
    for _ in range(tries):
        try:
            return ingest_paper(pid)
        except Exception as e:  # noqa: BLE001
            err = e
            if pdf.exists() and not looks_like_pdf(pdf):
                pdf.unlink()          # truncated file would be reused forever by the fetcher
            time.sleep(5)
    raise err


def cmd_seed(args) -> int:
    from ingestion.embedder import list_indexed_papers
    ids = read_ids(CORE) + ([] if args.core else read_ids(ADDED))
    added, skipped, failed = [], [], []
    for i, pid in enumerate(ids, 1):
        try:
            res = ingest(pid)
        except Exception as e:  # noqa: BLE001
            print(f"[{i}/{len(ids)}] {pid}  FAILED: {e}")
            failed.append(pid)
            continue
        if res["status"] == "already_indexed":
            print(f"[{i}/{len(ids)}] {pid}  already indexed")
            skipped.append(pid)
        elif res["chunks_added"] == 0:
            print(f"[{i}/{len(ids)}] {pid}  NO CHUNKS (parse problem): {res.get('title')}")
            failed.append(pid)
        else:
            print(f"[{i}/{len(ids)}] {pid}  +{res['chunks_added']} chunks  {res['title']}")
            added.append(pid)
            time.sleep(3)             # be polite to arxiv.org
    papers = list_indexed_papers()
    print(f"\nadded {len(added)}, skipped {len(skipped)}, failed {len(failed)}: {failed}")
    print(f"indexed papers now: {len(papers)}")
    return 1 if failed else 0


def cmd_list(_args) -> int:
    from ingestion.embedder import list_indexed_papers
    papers = sorted(list_indexed_papers(), key=lambda p: p["paper_id"])
    for p in papers:
        print(f"{p['paper_id']:<14} {p['title'][:90]}")
    print(f"{len(papers)} papers")
    return 0


def cmd_delete(args) -> int:
    from ingestion.embedder import delete_paper
    from ingestion.fetcher import PAPERS_DIR, safe_id
    for pid in args.delete:
        n = delete_paper(pid)
        print(f"{pid}: deleted {n} chunks")
        if args.delete_pdf:
            pdf = PAPERS_DIR / f"{safe_id(pid)}.pdf"
            if pdf.exists():
                pdf.unlink()
                print(f"{pid}: removed {pdf}")
    return 0


def main() -> int:
    if not (Path.cwd() / "ingestion").is_dir():
        sys.exit("Run this from the repo root (the folder containing ingestion/).")
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--core", action="store_true", help="index only the original 28 papers")
    ap.add_argument("--delete", nargs="+", metavar="ID")
    ap.add_argument("--delete-pdf", action="store_true")
    args = ap.parse_args()
    if args.list:
        return cmd_list(args)
    if args.delete:
        return cmd_delete(args)
    return cmd_seed(args)


if __name__ == "__main__":
    raise SystemExit(main())
