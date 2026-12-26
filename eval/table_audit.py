# eval/table_audit.py
"""Structural audit of a chunk export: how tables and page furniture survive chunking.

  python -m eval.table_audit data/chunks_export.json.gz data/chunks_control.json.gz data/chunks_tables.json.gz

Per export:
  table_blocks          markdown tables (3+ '|' rows) found in chunks
  without_caption       of those, in a chunk with no line starting "TABLE n"/"Table n"
                        (the caption must travel in the same chunk as the rows)
  dangling_captions     chunks whose last line is a table caption (the rows sit elsewhere)
  furniture_chunks      chunks containing a standalone page number followed by "PREPRINT"
  same_text_as_first    share of chunk texts identical to the first export (parser drift check)
No models needed.
"""
import gzip
import json
import re
import sys
from pathlib import Path

CAP = re.compile(r"(?:TABLE|Table)\s+[IVXLC\d]+")
from ingestion.chunker import TABLE_CAPTION_RE as CAP_LINE   # one definition of "caption"
BLOCK = re.compile(r"(?:^[ \t]*\|.*\|[ \t]*$\n?){3,}", re.M)


def load(path: str) -> list[str]:
    raw = Path(path).read_bytes()
    return json.loads(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)["documents"]


def audit(docs: list[str]) -> dict:
    blocks = nocap = 0
    for t in docs:
        for m in BLOCK.finditer(t):
            blocks += 1
            if not any(CAP_LINE.match(l) for l in t.splitlines()):
                nocap += 1
    dangling = sum(1 for t in docs if t.strip() and CAP_LINE.match(t.strip().splitlines()[-1]))
    furniture = sum(1 for t in docs if re.search(r"\n\s*\d{1,3}\s*\n\s*\n\s*PREPRINT", t))
    return {"chunks": len(docs), "table_blocks": blocks, "without_caption": nocap,
            "without_caption_pct": round(nocap / blocks, 3) if blocks else None,
            "dangling_captions": dangling, "furniture_chunks": furniture}


def main():
    first = None
    for p in sys.argv[1:]:
        docs = load(p)
        a = audit(docs)
        if first is None:
            first = set(docs)
        else:
            a["same_text_as_first"] = round(sum(d in first for d in docs) / len(docs), 3)
        print(Path(p).name, json.dumps(a))


if __name__ == "__main__":
    main()
