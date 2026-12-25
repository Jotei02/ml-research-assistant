# eval/compare.py
"""Paired comparisons between runs on the same questions: difference, 95% bootstrap CI,
exact McNemar p. Every "X beats Y" claim in the write-up comes from here.

  python -m eval.compare phaseB_control_gold phaseB_tables_gold            # retrieval, Hit@5
  python -m eval.compare base hybrid rerank_bge --k 3 5 8 12                # several vs the first
  python -m eval.compare final_full smoke_x --answers                      # end to end, correct

Labels name files in eval/results/: <label>_retrieval.json, or <label>_answers.json with
--answers. The first label is the baseline. Writes eval/results/compare_<labels>.md.
"""
import argparse
import json
from pathlib import Path

from eval.metrics import bootstrap_diff_ci, mcnemar_exact

RESULTS = Path(__file__).resolve().parent / "results"


def per_question(label: str, answers: bool, field: str) -> dict:
    """{question: rank or None} for retrieval, {question: 0/1} for answers."""
    if answers:
        d = json.loads((RESULTS / f"{label}_answers.json").read_text())
        return {r["question"]: int(r["correct"]) for r in d["records"] if r["kind"] == "in"}
    d = json.loads((RESULTS / f"{label}_retrieval.json").read_text())
    return {p["question"]: p[field] for p in d["per_question"]}


def hits(ranks: list, k: int) -> list[int]:
    return [int(r is not None and r <= k) for r in ranks]


def compare(labels: list[str], ks: list[int], answers: bool, field: str) -> str:
    runs = {l: per_question(l, answers, field) for l in labels}
    base = labels[0]
    common = [q for q in runs[base] if all(q in runs[l] for l in labels)]
    metric = ["correct"] if answers else [f"Hit@{k}" for k in ks]
    lines = [f"# Paired comparison vs `{base}` ({len(common)} shared questions)", "",
             "Diff = other − baseline. CI: paired bootstrap 95%, 10k resamples. "
             "p: exact McNemar on the questions where the two disagree.", "",
             "| Run | Metric | Value | Diff | 95% CI | wins/losses | p |",
             "| --- | --- | --- | --- | --- | --- | --- |"]
    for m, k in zip(metric, ks if not answers else [None]):
        def vec(l):
            v = [runs[l][q] for q in common]
            return v if answers else hits(v, k)
        a = vec(base)
        lines.append(f"| {base} | {m} | {sum(a) / len(a):.3f} | — | — | — | — |")
        for l in labels[1:]:
            b = vec(l)
            ci = bootstrap_diff_ci(a, b)
            mc = mcnemar_exact(a, b)
            star = " *" if ci["significant"] and mc["p"] < 0.05 else ""
            lines.append(f"| {l} | {m} | {sum(b) / len(b):.3f} | {ci['diff']:+.3f}{star} | "
                         f"[{ci['ci_low']:+.3f}, {ci['ci_high']:+.3f}] | "
                         f"{mc['wins']}/{mc['losses']} | {mc['p']:.3f} |")
    lines += ["", "\\* CI excludes zero AND McNemar p < 0.05. Adopt a change as the new default only "
              "then: with few discordant questions the bootstrap CI alone is overconfident "
              "(judge check 2026-12-23: 0/4 discordant, CI excluded zero, p = 0.125)."]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("labels", nargs="+")
    ap.add_argument("--k", type=int, nargs="+", default=[5])
    ap.add_argument("--answers", action="store_true")
    ap.add_argument("--field", default="rank_reranked",
                    help="retrieval rank column: rank_reranked | rank_semantic | rank_semantic15")
    ap.add_argument("--out")
    a = ap.parse_args()
    md = compare(a.labels, a.k, a.answers, a.field)
    out = Path(a.out) if a.out else RESULTS / f"compare_{'_vs_'.join(a.labels)[:120]}.md"
    out.write_text(md)
    print(md)


if __name__ == "__main__":
    main()
