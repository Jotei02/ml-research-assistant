# eval/failure_analysis.py
"""Classify wrong in-corpus answers by root cause (no LLM calls).

  python -m eval.failure_analysis --run qwen3emb_top8

For each wrong answer, re-run retrieve(q) with the current config (deterministic) and check
whether the gold evidence quote was among the chunks the model saw:
  retrieval miss  : evidence not in the top-k  -> fix retrieval / chunking
  generation miss : evidence was given, answer still judged wrong -> fix prompt / model
Also reports the same split for correct answers (were some right without the evidence?).
"""
import argparse
import json
from collections import Counter

from eval.make_gold import read_jsonl, GOLD
from eval.metrics import is_relevant
from eval.retrieval_eval import RESULTS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    args = ap.parse_args()
    from retrieval.retriever import retrieve

    gold = {r["question"]: r for r in read_jsonl(GOLD)}
    recs = [r for r in json.loads((RESULTS / f"{args.run}_answers.json").read_text())["records"]
            if r["kind"] == "in" and not r["answer"].startswith("ERROR")]
    rows, table = [], Counter()
    for r in recs:
        g = gold[r["question"]]
        seen = any(is_relevant(g["evidence"], c.text) for c in retrieve(r["question"]))
        cause = ("ok" if r["correct"] else "generation miss" if seen else "retrieval miss")
        if r["correct"] and not seen:
            cause = "right without evidence"
        table[cause] += 1
        rows.append({"question": r["question"], "type": g["type"], "cause": cause,
                     "why": r.get("why", ""), "answer": r["answer"][:400], "gold": g["answer"]})
    out = {"run": args.run, "n": len(recs), "causes": dict(table), "rows": rows}
    (RESULTS / f"{args.run}_failures.json").write_text(json.dumps(out, indent=1))
    lines = [f"# Failure analysis: {args.run}", "", "| cause | n |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in table.most_common()]
    for cause in ("retrieval miss", "generation miss"):
        lines += ["", f"## {cause}", ""]
        lines += [f"- [{x['type']}] **{x['question']}** — judge: {x['why']}" for x in rows if x["cause"] == cause]
    (RESULTS / f"{args.run}_failures.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:8]))


if __name__ == "__main__":
    main()
