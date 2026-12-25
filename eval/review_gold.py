# eval/review_gold.py
"""Judge spot check: writes a markdown sheet with every question two judges disagree on,
plus a seeded random sample of the ones they agree on, for a human to mark.

    python -m eval.review_gold eval/results/final_full_answers.json \
        eval/results/final_full_rejudge_gptoss_answers.json --sample 15

Mark each item's "Your verdict" line with 1 (correct) or 0 (wrong), then run with --score
on the marked sheet to get each judge's agreement with you.
"""
import argparse
import json
import random
import re
from pathlib import Path


def load(path):
    d = json.loads(Path(path).read_text())
    return d["meta"].get("judge", path), [r for r in d["records"] if r["kind"] == "in"]


def build(a_path, b_path, sample, seed, out):
    ja, A = load(a_path)
    jb, B = load(b_path)
    assert [r["question"] for r in A] == [r["question"] for r in B], "files are not the same run"
    idx = list(range(len(A)))
    dis = [i for i in idx if A[i]["correct"] != B[i]["correct"]]
    agree = [i for i in idx if i not in dis]
    rnd = sorted(random.Random(seed).sample(agree, min(sample, len(agree))))
    lines = [f"# Judge spot check: {ja} vs {jb}", "",
             f"{len(dis)} disagreements + {len(rnd)} random agreements (seed {seed}), "
             f"out of {len(idx)} in-corpus answers. The judge verdicts are hidden below each item "
             "so you decide first. Replace `?` with 1 (correct) or 0 (wrong).", ""]
    for n, i in enumerate(dis + rnd, 1):
        a, b = A[i], B[i]
        tag = "disagreement" if i in dis else "agreement"
        lines += [f"## {n}. [{tag}] q{i}", "",
                  f"**Question:** {a['question']}", "",
                  f"**Gold answer:** {a['gold_answer']}", "",
                  "**System answer:**", "", *["> " + l for l in a["answer"].splitlines() or [""]], "",
                  f"**Your verdict:** ?", "",
                  "<details><summary>Judges</summary>", "",
                  f"- {ja}: {a['correct']} — {a.get('why', '')}",
                  f"- {jb}: {b['correct']} — {b.get('why', '')}", "",
                  "</details>", ""]
    Path(out).write_text("\n".join(lines))
    print(f"wrote {out}: {len(dis)} disagreements + {len(rnd)} random")


def score(sheet, a_path, b_path):
    ja, A = load(a_path)
    jb, B = load(b_path)
    marks = re.findall(r"^## \d+\. \[\w+\] q(\d+).*?\*\*Your verdict:\*\* *([01?])",
                       Path(sheet).read_text(), flags=re.S | re.M)
    done = [(int(i), int(v)) for i, v in marks if v != "?"]
    if not done:
        raise SystemExit("no verdicts marked yet")
    for name, R in ((ja, A), (jb, B)):
        hit = sum(R[i]["correct"] == v for i, v in done)
        print(f"{name}: agrees with you on {hit}/{len(done)}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("a")
    p.add_argument("b")
    p.add_argument("--sample", type=int, default=15)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--out", default="eval/results/judge_review.md")
    p.add_argument("--score", metavar="SHEET")
    args = p.parse_args()
    if args.score:
        score(args.score, args.a, args.b)
    else:
        build(args.a, args.b, args.sample, args.seed, args.out)
