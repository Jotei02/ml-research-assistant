# eval/summarize_answers.py
"""Re-summarize answer-eval runs, dropping records whose ask() crashed (ERROR: ...).

  python -m eval.summarize_answers baseline28 qwen3emb_norerank
The first run is the reference: each later run also gets paired wins/losses on the
in-corpus questions both runs answered (only discordant pairs carry information), a paired
bootstrap 95% CI on the accuracy difference, and an exact McNemar p-value.
"""
import json, sys
from eval.answer_eval import summarize
from eval.metrics import bootstrap_diff_ci, mcnemar_exact
from eval.retrieval_eval import RESULTS

rows, ref = [], None
for label in sys.argv[1:]:
    d = json.loads((RESULTS / f"{label}_answers.json").read_text())
    recs = [r for r in d["records"] if not r["answer"].startswith("ERROR")]
    s = summarize(recs)
    ins = {r["question"]: r["correct"] for r in recs if r["kind"] == "in"}
    if ref is None:
        ref, s["paired_vs_ref"] = ins, "reference"
    else:
        common = sorted(set(ref) & set(ins))
        a, b = [ref[q] for q in common], [ins[q] for q in common]
        m, ci = mcnemar_exact(a, b), bootstrap_diff_ci(a, b)
        s["paired_vs_ref"] = f"+{m['wins']}/-{m['losses']} of {len(common)}"
        s["diff_95ci"] = f"{ci['diff']:+.3f} [{ci['ci_low']:+.3f}, {ci['ci_high']:+.3f}]"
        s["mcnemar_p"] = m["p"]
    rows.append((label, len(d["records"]) - len(recs), s))
keys = ["n_in", "n_oos", "correct", "cited_gold_paper", "oos_declined",
        "oos_declined_near_miss", "oos_declined_unrelated", "latency_median_s", "paired_vs_ref",
        "diff_95ci", "mcnemar_p"]
print("| run | crashed | " + " | ".join(keys) + " |")
print("|---" * (len(keys) + 2) + "|")
for label, n_err, s in rows:
    print(f"| {label} | {n_err} | " + " | ".join(str(s.get(k, "")) for k in keys) + " |")
