# eval/routing_eval.py
"""
Gate precision/recall across thresholds (project question 3). No LLM needed.

  python -m eval.routing_eval --label baseline

In-corpus questions  = gold set questions (answerable by construction).
Out-of-corpus        = eval/oos_questions.jsonl  ({"question", "kind": "unrelated" | "near_miss"}).
near_miss = on-topic but not covered by the corpus (e.g. DL for cuffless BP when papers use regression).
Gate: pass to local answering iff best rerank score >= threshold.
Run from the repo root. Writes eval/results/<label>_routing.{json,md}.
"""
import argparse
import os
import json
from pathlib import Path

from eval.make_gold import read_jsonl, GOLD
from eval.metrics import gate_sweep, frange
from eval.retrieval_eval import select_index, git_rev, RESULTS

OOS = Path(__file__).resolve().parent / "oos_questions.jsonl"


def to_markdown(label, meta, in_scores, out_rows, sweep, current):
    best = max(sweep, key=lambda r: (r["f1"], r["threshold"]))
    L = [f"# Routing gate: {label}", "",
         f"commit `{meta['git']}` · {len(in_scores)} in-corpus, {len(out_rows)} out-of-corpus · "
         f"current LOCAL_MIN_SCORE = {current}", "",
         "| Threshold | Precision | Recall | F1 | FP (answered w/o evidence) | FN (needless ArXiv) |",
         "| --- | --- | --- | --- | --- | --- |"]
    for r in sweep:
        mark = " **<- current**" if abs(r["threshold"] - current) < 1e-6 else (" **<- best F1**" if r is best else "")
        L.append(f"| {r['threshold']}{mark} | {r['precision']:.3f} | {r['recall']:.3f} | {r['f1']:.3f} | {r['fp']} | {r['fn']} |")
    L += ["", "## Out-of-corpus scores (highest first; these are the false-accept risks)", ""]
    for r in sorted(out_rows, key=lambda r: -r["score"]):
        L.append(f"- {r['score']:.2f} [{r['kind']}] {r['question']}")
    lo = sorted(in_scores)[:5]
    L += ["", f"Lowest in-corpus scores: {', '.join(f'{s:.2f}' for s in lo)}"]
    return "\n".join(L) + "\n"


def data_thresholds(in_scores, out_scores, n=40):
    """Candidate thresholds from the observed scores (any reranker scale): midpoints between
    neighbouring distinct scores, thinned to about n values."""
    xs = sorted({round(x, 4) for x in in_scores + out_scores if x != float("-inf")})
    mids = [round((a + b) / 2, 4) for a, b in zip(xs, xs[1:])]
    step = max(1, len(mids) // n)
    return mids[::step]


def best_threshold(label: str) -> float:
    """Best-F1 threshold of a saved routing run (ties: the higher, stricter one)."""
    d = json.loads((RESULTS / f"{label}_routing.json").read_text())
    return max(d["sweep"], key=lambda r: (r["f1"], r["threshold"]))["threshold"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--gold", default=str(GOLD))
    ap.add_argument("--chroma-dir")
    ap.add_argument("--collection")
    args = ap.parse_args()

    gold, oos = read_jsonl(Path(args.gold)), read_jsonl(OOS)
    if not gold:
        raise SystemExit("No gold rows. Run: python -m eval.make_gold review")
    select_index(args.chroma_dir, args.collection)
    from retrieval.retriever import retrieve, LOCAL_MIN_SCORE

    def best(q):
        r = retrieve(q, min_score=None)
        return r[0].rerank_score if r else float("-inf")

    in_scores = [best(r["question"]) for r in gold]
    out_rows = [{"question": r["question"], "kind": r.get("kind", "unrelated"), "score": best(r["question"])} for r in oos]
    sweep = gate_sweep(in_scores, [r["score"] for r in out_rows], data_thresholds(in_scores, [r["score"] for r in out_rows]))
    # also evaluate at the exact current threshold
    cur = gate_sweep(in_scores, [r["score"] for r in out_rows], [LOCAL_MIN_SCORE])[0]
    sweep = sorted(sweep + [cur], key=lambda r: r["threshold"])

    meta = {"git": git_rev()}
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / f"{args.label}_routing.json").write_text(json.dumps(
        {"meta": meta, "current": LOCAL_MIN_SCORE, "in_scores": in_scores, "out": out_rows, "sweep": sweep}, indent=1))
    md = to_markdown(args.label, meta, in_scores, out_rows, sweep, LOCAL_MIN_SCORE)
    (RESULTS / f"{args.label}_routing.md").write_text(md)
    print(md)


if __name__ == "__main__":
    main()
