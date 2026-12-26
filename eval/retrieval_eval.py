# eval/retrieval_eval.py
"""
Retrieval quality on the gold set (project question 1).

  python -m eval.retrieval_eval --label baseline
  python -m eval.retrieval_eval --label chunk200 --chroma-dir data/chroma_200 --collection ml_papers_200

Run from the repo root. Needs the embedding model + reranker (cached by sentence-transformers).
No LLM is involved.

Variants measured for every question:
  semantic      top-k by embedding distance only (reranker off)
  reranked      current pipeline: semantic top-15 -> cross-encoder -> top-k (MAX_PER_SECTION applied)
  semantic@15   did the right chunk even reach the reranker? (ceiling for 'reranked')

Writes eval/results/<label>_retrieval.{json,md}. Each row is tied to the config and git commit so the
"before" number in the decision log can be reproduced.
"""

import argparse
import json
import subprocess
from pathlib import Path

from eval.make_gold import read_jsonl, GOLD
from eval.metrics import first_relevant_rank, summarize_ranks

RESULTS = Path(__file__).resolve().parent / "results"
K = 5


def git_rev() -> str:
    try:
        rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
        dirty = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout.strip()
        return (rev or "no-commit") + ("+dirty" if dirty else "")
    except Exception:
        return "no-git"


def select_index(chroma_dir: str | None, collection: str | None):
    """Point the embedder at an alternative index (for chunking ablations)."""
    from ingestion import embedder
    if chroma_dir:
        embedder.CHROMA_DIR = Path(chroma_dir)
    if collection:
        embedder.COLLECTION_NAME = collection
    embedder._collection = None
    embedder._chroma_client = None


def evaluate(gold: list[dict], semantic_fn, reranked_fn, k: int = K) -> dict:
    """semantic_fn(q, n) -> list[text] by distance; reranked_fn(q, k) -> list[(text, section)].
    Functions are injected so this can be tested without models."""
    per_q, r_sem, r_rer, r_sem15 = [], [], [], []
    for row in gold:
        q, ev = row["question"], row["evidence"]
        sem = semantic_fn(q, 15)
        rer = reranked_fn(q, k)
        rs = first_relevant_rank(ev, sem[:k])
        rr = first_relevant_rank(ev, [t for t, _ in rer])
        r15 = first_relevant_rank(ev, sem)
        r_sem.append(rs); r_rer.append(rr); r_sem15.append(r15)
        per_q.append({
            "id": row.get("id"), "question": q, "type": row.get("type"),
            "paper_id": row.get("paper_id"), "gold_section": row.get("section"),
            "rank_semantic": rs, "rank_reranked": rr, "rank_semantic15": r15,
            "reranked_sections": [s for _, s in rer],
        })
    return {
        "semantic": summarize_ranks(r_sem, k),
        "reranked": summarize_ranks(r_rer, k),
        "semantic@15": summarize_ranks(r_sem15, 15),
        "per_question": per_q,
    }


def by_type(per_q: list[dict], k: int = K) -> dict:
    out = {}
    for t in sorted({p["type"] for p in per_q if p["type"]}):
        rows = [p for p in per_q if p["type"] == t]
        out[t] = summarize_ranks([p["rank_reranked"] for p in rows], k)
    return out


def to_markdown(label: str, meta: dict, res: dict, k: int = K) -> str:
    lines = [f"# Retrieval: {label}", "",
             f"commit `{meta['git']}` · index `{meta['chroma_dir']}`/`{meta['collection']}` · "
             f"{res['semantic']['n']} questions", "",
             f"| Variant | Hit@{k} | MRR@{k} |", "| --- | --- | --- |"]
    lines.append(f"| semantic only | {res['semantic'][f'hit@{k}']:.3f} | {res['semantic'][f'mrr@{k}']:.3f} |")
    lines.append(f"| semantic + reranker | {res['reranked'][f'hit@{k}']:.3f} | {res['reranked'][f'mrr@{k}']:.3f} |")
    lines.append(f"| semantic top-15 (reranker ceiling) | {res['semantic@15']['hit@15']:.3f} | - |")
    lines += ["", "By question type (reranked):", "", f"| Type | n | Hit@{k} | MRR@{k} |", "| --- | --- | --- | --- |"]
    for t, s in by_type(res["per_question"], k).items():
        lines.append(f"| {t} | {s['n']} | {s[f'hit@{k}']:.3f} | {s[f'mrr@{k}']:.3f} |")
    misses = [p for p in res["per_question"] if p["rank_reranked"] is None]
    lines += ["", f"## Misses ({len(misses)}): start here for the failure table", ""]
    for p in misses:
        reached = "reached reranker, reranker dropped it" if p["rank_semantic15"] else "never retrieved (embedding stage)"
        lines.append(f"- `{p['id']}` ({p['gold_section']}): {p['question']}  \n  -> {reached}")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--gold", default=str(GOLD))
    ap.add_argument("--chroma-dir")
    ap.add_argument("--collection")
    ap.add_argument("--k", type=int, default=K,
                    help="list length; ranks up to k are kept, so k=12 also gives Hit@3/5/8")
    args = ap.parse_args()

    gold = read_jsonl(Path(args.gold))
    if not gold:
        raise SystemExit(f"No gold rows in {args.gold}. Run: python -m eval.make_gold review")

    select_index(args.chroma_dir, args.collection)
    from ingestion import embedder
    from retrieval.retriever import retrieve

    def semantic_fn(q, n):
        return embedder.query_collection(q, n_results=n)["documents"][0]

    def reranked_fn(q, k):
        return [(c.text, c.section) for c in retrieve(q, top_k=k)]

    import os
    from retrieval import retriever
    res = evaluate(gold, semantic_fn, reranked_fn, k=args.k)
    meta = {"git": git_rev(), "chroma_dir": str(embedder.CHROMA_DIR), "collection": embedder.COLLECTION_NAME,
            "embed_model": embedder.EMBED_MODEL_NAME, "k": args.k, "gold": args.gold,
            "search": retriever.SEARCH, "reranker": retriever.RERANKER_MODEL_NAME,
            "max_per_section": retriever.MAX_PER_SECTION, "top_k_env": os.getenv("TOP_K")}
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / f"{args.label}_retrieval.json").write_text(json.dumps({"meta": meta, **res}, indent=1))
    md = to_markdown(args.label, meta, res, k=args.k)
    (RESULTS / f"{args.label}_retrieval.md").write_text(md)
    print(md)


if __name__ == "__main__":
    main()
