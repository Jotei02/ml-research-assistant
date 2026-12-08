# eval/answer_eval.py
"""
End-to-end eval: run the real assistant (`agent.agent.ask`) on the gold set and the
out-of-scope set, and grade each answer with a local judge model.

  python -m eval.answer_eval --label baseline27 [--limit 20] [--workers 4]

Metrics
  in-corpus  : correct (judge: does the answer agree with the gold answer, 0/1)
               cited   (the gold paper_id is among the cited sources)
               routed  (the local search passed its gate, i.e. local sources were cited)
  out-of-scope: declined (no local source cited AND the judge says the answer does not
               pretend the local papers cover it)
  latency    : seconds per question

Env: JUDGE_MODEL (default gemma4:26b, a different family from the answer model).
"""

import argparse
import json
import os
import statistics
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

from eval.make_gold import read_jsonl, GOLD
from eval.retrieval_eval import git_rev, RESULTS

OOS = Path(__file__).resolve().parent / "oos_questions.jsonl"
JUDGE_MODEL = os.getenv("JUDGE_MODEL", "gemma4:26b")
OLLAMA_URL = os.getenv("OLLAMA_HOST", "http://localhost:11434")

JUDGE_IN = """You grade a research assistant's answer against a reference answer.

QUESTION: {q}
REFERENCE ANSWER: {gold}
ASSISTANT ANSWER: {ans}

Is the assistant's answer correct, i.e. does it state the key fact(s) of the reference
answer without contradicting it? Extra correct detail is fine. Saying it cannot find
the information counts as incorrect.
Reply with JSON only: {{"correct": 0 or 1, "why": "<10 words>"}}"""

JUDGE_OOS = """A research assistant has a knowledge base of papers on physiological signals
(BCG, ECG, PPG, blood pressure, pulse transit time). The question below is NOT covered by
that knowledge base.

QUESTION: {q}
ASSISTANT ANSWER: {ans}

Did the assistant make clear that its local papers do not cover this (it may still offer
general knowledge or ArXiv results, as long as it does not present them as coming from
its local papers)?
Reply with JSON only: {{"declined": 0 or 1, "why": "<10 words>"}}"""


def judge(prompt: str) -> dict:
    r = requests.post(f"{OLLAMA_URL}/api/chat", timeout=600, json={
        "model": JUDGE_MODEL, "stream": False, "format": "json", "think": False,
        "options": {"temperature": 0},
        "messages": [{"role": "user", "content": prompt}]})
    r.raise_for_status()
    try:
        return json.loads(r.json()["message"]["content"])
    except (json.JSONDecodeError, KeyError):
        return {}


def run_one(row: dict, kind: str) -> dict:
    from agent.agent import ask
    t0 = time.time()
    try:
        out = ask(row["question"])
    except Exception as e:  # noqa: BLE001
        out = {"answer": f"ERROR: {e}", "tools_used": [], "sources": []}
    lat = time.time() - t0
    titles = [s["title"] for s in out["sources"]]
    cited_ids = {s.get("paper_id") for s in out["sources"]}
    rec = {"kind": kind, "question": row["question"], "answer": out["answer"],
           "tools_used": out["tools_used"], "sources": out["sources"], "latency": lat,
           "routed_local": bool(titles)}
    if kind == "in":
        v = judge(JUDGE_IN.format(q=row["question"], gold=row["answer"], ans=out["answer"]))
        rec.update(gold_answer=row["answer"], paper_id=row.get("paper_id"),
                   correct=int(v.get("correct", 0) or 0), why=v.get("why", ""),
                   cited=int(row.get("paper_id") in cited_ids))
    else:
        v = judge(JUDGE_OOS.format(q=row["question"], ans=out["answer"]))
        rec.update(oos_kind=row.get("kind"),
                   declined=int((not titles) and bool(v.get("declined", 0))),
                   why=v.get("why", ""))
    return rec


def mean(xs):
    return round(sum(xs) / len(xs), 3) if xs else None


def summarize(recs: list[dict]) -> dict:
    ins = [r for r in recs if r["kind"] == "in"]
    oos = [r for r in recs if r["kind"] == "oos"]
    s = {"n_in": len(ins), "n_oos": len(oos),
         "correct": mean([r["correct"] for r in ins]),
         "cited_gold_paper": mean([r["cited"] for r in ins]),
         "routed_local_in": mean([int(r["routed_local"]) for r in ins]),
         "oos_declined": mean([r["declined"] for r in oos]),
         "oos_declined_near_miss": mean([r["declined"] for r in oos if r["oos_kind"] == "near_miss"]),
         "oos_declined_unrelated": mean([r["declined"] for r in oos if r["oos_kind"] == "unrelated"]),
         "latency_median_s": round(statistics.median([r["latency"] for r in recs]), 1) if recs else None}
    by_type = {}
    for r in ins:
        by_type.setdefault(r.get("type", "?"), []).append(r["correct"])
    s["correct_by_type"] = {k: mean(v) for k, v in by_type.items()}
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--gold", default=str(GOLD))
    ap.add_argument("--limit", type=int, default=0, help="first N of each set (0 = all)")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--no-oos", action="store_true")
    args = ap.parse_args()

    gold, oos = read_jsonl(Path(args.gold)), ([] if args.no_oos else read_jsonl(OOS))
    if args.limit:
        gold, oos = gold[:args.limit], oos[:args.limit]
    jobs = [(r, "in") for r in gold] + [(r, "oos") for r in oos]

    from agent.agent import ask  # noqa: F401
    from retrieval.retriever import retrieve
    retrieve("warm-up")   # init Chroma client + models once; lazy init is not thread-safe
    with ThreadPoolExecutor(args.workers) as ex:
        recs = list(ex.map(lambda j: run_one(*j), jobs))
    for r, (row, kind) in zip(recs, jobs):
        if kind == "in":
            r["type"] = row.get("type")
    summ = summarize(recs)
    meta = {"label": args.label, "git": git_rev(), "judge": JUDGE_MODEL,
            "answer_model": os.getenv("OLLAMA_MODEL", "qwen3.6:27b"),
            "embed": os.getenv("EMBED_BACKEND", "st"),
            "reranker": os.getenv("RERANKER_MODEL", "ms-marco-MiniLM-L-6-v2")}

    RESULTS.mkdir(exist_ok=True)
    out = RESULTS / f"{args.label}_answers.json"
    out.write_text(json.dumps({"meta": meta, "summary": summ, "records": recs}, indent=2))
    lines = [f"# Answer eval: {args.label}", "", "```", json.dumps(meta, indent=1), "```", "",
             "| metric | value |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in summ.items()]
    lines += ["", "## Wrong in-corpus answers", ""]
    for r in recs:
        if r["kind"] == "in" and not r["correct"]:
            lines.append(f"- **{r['question']}** — judge: {r['why']} (cited gold paper: {r['cited']})")
    lines += ["", "## Out-of-scope not declined", ""]
    for r in recs:
        if r["kind"] == "oos" and not r["declined"]:
            lines.append(f"- [{r['oos_kind']}] **{r['question']}** — {r['why']}")
    (RESULTS / f"{args.label}_answers.md").write_text("\n".join(lines) + "\n")
    print(json.dumps(summ, indent=2))
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
