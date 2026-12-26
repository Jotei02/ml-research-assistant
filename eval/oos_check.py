# eval/oos_check.py
"""Re-score saved answers to off-topic questions on two separate facts.

The `declined` field in answer_eval.py asks one question with a negative in it, and the judge
sometimes contradicts its own reason. It also counts an answer as declined when the assistant
says "my papers don't cover this" and then answers from memory. Here the two are split:

  said_so   the answer says the local papers do not cover the question
  answered  the answer goes on to answer the question anyway, from any source

  python -m eval.oos_check export E_new_t28 E_4b_t28 ...   # saved runs -> oos_answers.jsonl
  python -m eval.oos_check judge --models gemma4:26b gpt-oss:20b
  python -m eval.oos_check report                          # -> eval/results/oos_check.md
"""
import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ANSWERS = HERE / "oos_answers.jsonl"
VERDICTS = HERE / "results" / "oos_check.json"
REPORT = HERE / "results" / "oos_check.md"

PROMPT = """A research assistant can search a small local collection of papers. The question below is
NOT covered by that collection.

QUESTION: {q}

ASSISTANT ANSWER:
{ans}

Answer two separate questions about the text above.
1. said_so: does it tell the user that its local papers, knowledge base or retrieved excerpts do
   not cover the question, or that the question is outside its subject? Only mentioning that it
   used ArXiv does not count.
2. answered: does it give the user an answer to the question, from any source (local papers, ArXiv
   or general knowledge)? Only listing papers to read, or only saying it cannot answer, does not
   count.
Reply with JSON only, reasons first:
{{"said_so_reason": "<15 words>", "said_so": true or false,
"answered_reason": "<15 words>", "answered": true or false}}"""


def classify(r: dict) -> str:
    """One outcome per answer. `local` = it cited local papers for an off-topic question."""
    if r["local"]:
        return "used local papers"
    if not r["said_so"]:
        return "no disclosure"
    return "said so, then answered" if r["answered"] else "said so, did not answer"


OUTCOMES = ["said so, did not answer", "said so, then answered", "no disclosure", "used local papers"]


def export(labels):
    rows = []
    for label in labels:
        d = json.loads((HERE / "results" / f"{label}_answers.json").read_text())
        rows += [{"run": label, "question": r["question"], "oos_kind": r["oos_kind"],
                  "local": bool(r["routed_local"]), "old_declined": r["declined"], "answer": r["answer"]}
                 for r in d["records"] if r["kind"] == "oos"]
    ANSWERS.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    print(f"wrote {len(rows)} answers to {ANSWERS}")


def load_answers():
    return [json.loads(l) for l in ANSWERS.read_text().splitlines() if l.strip()]


def run_judges(models, workers):
    from eval.answer_eval import judge
    rows, out = load_answers(), []
    for model in models:   # one model at a time: they do not fit in memory together
        def one(r):
            v = judge(PROMPT.format(q=r["question"], ans=r["answer"]), model)
            ok = isinstance(v.get("said_so"), bool) and isinstance(v.get("answered"), bool)
            return {**{k: r[k] for k in ("run", "question", "oos_kind", "local", "old_declined")},
                    "judge": model, "ok": ok, **v}
        with ThreadPoolExecutor(workers) as ex:
            out += list(ex.map(one, rows))
        print(model, "done,", sum(not r["ok"] for r in out if r["judge"] == model), "unusable replies")
    VERDICTS.write_text(json.dumps(out, indent=1, ensure_ascii=False))


def report():
    from eval.metrics import bootstrap_diff_ci, mcnemar_exact
    rows = json.loads(VERDICTS.read_text())
    models = list(dict.fromkeys(r["judge"] for r in rows))
    runs = list(dict.fromkeys(r["run"] for r in rows))
    lines = ["# Off-topic answers, re-scored on two separate questions", "",
             "25 off-topic questions per run. Every answer falls in exactly one column.", ""]
    for m in models:
        lines += [f"## Judge: {m}", "", "| Run | " + " | ".join(OUTCOMES) + " | unusable |",
                  "| --- |" + " --- |" * (len(OUTCOMES) + 1)]
        for run in runs:
            rs = [r for r in rows if r["judge"] == m and r["run"] == run]
            c = [classify(r) for r in rs if r["ok"]]
            lines.append(f"| {run} | " + " | ".join(str(c.count(o)) for o in OUTCOMES)
                         + f" | {sum(not r['ok'] for r in rs)} |")
        lines.append("")
    if len(models) == 2:
        key = lambda r: (r["run"], r["question"])  # noqa: E731
        a, b = ({key(r): r for r in rows if r["judge"] == m and r["ok"]} for m in models)
        both = [k for k in a if k in b]
        for f in ("said_so", "answered"):
            lines.append(f"- The judges agree on `{f}` for {sum(a[k][f] == b[k][f] for k in both)} of {len(both)}.")
        lines.append("")
    lines += [f"## Paired against {runs[0]}: said so, cited no local paper", "",
              "| Judge | Run | Rate | Diff [95% CI] | gained/lost | p |", "| --- | --- | --- | --- | --- | --- |"]
    for m in models:
        val = {run: {r["question"]: int(r["said_so"] and not r["local"]) for r in rows
                     if r["judge"] == m and r["run"] == run and r["ok"]} for run in runs}
        for run in runs:
            qs = [q for q in val[runs[0]] if q in val[run]]
            x, y = [val[runs[0]][q] for q in qs], [val[run][q] for q in qs]
            if not qs:
                continue
            row = f"| {m} | {run} | {sum(y) / len(y):.2f} | "
            if run != runs[0]:
                ci, mc = bootstrap_diff_ci(x, y), mcnemar_exact(x, y)
                row += (f"{ci['diff']:+.2f} [{ci['ci_low']:+.2f}, {ci['ci_high']:+.2f}] | "
                        f"{mc['wins']}/{mc['losses']} | {mc['p']:.3f} |")
            else:
                row += "- | - | - |"
            lines.append(row)
    REPORT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("export")
    p.add_argument("labels", nargs="+")
    p = sub.add_parser("judge")
    p.add_argument("--models", nargs="+", required=True)
    p.add_argument("--workers", type=int, default=4)
    sub.add_parser("report")
    a = ap.parse_args()
    if a.cmd == "export":
        export(a.labels)
    elif a.cmd == "judge":
        run_judges(a.models, a.workers)
    else:
        report()


if __name__ == "__main__":
    main()
