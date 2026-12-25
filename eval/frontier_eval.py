# eval/frontier_eval.py
"""Claude Code with web search only, on a fixed sample of the same questions.

  python -m eval.frontier_eval sample             # writes eval/frontier_sample.jsonl
  python -m eval.frontier_eval run --limit 20     # answer the next 20 (resumable)
  python -m eval.frontier_eval export             # -> results/frontier_answers.json for the judge
Then, on the GPU: python -m eval.answer_eval --label frontier_judged --rejudge eval/results/frontier_answers.json
and:              python -m eval.compare local_t50_sample frontier_judged --answers

Isolation: each question runs in a new empty folder with only WebSearch and WebFetch, no MCP
servers, no user or project settings. Every tool call is logged and checked. Claude Code is not
told which papers the questions come from; it finds them on the web or not.
Off-topic questions are saved but not scored: declining them is a goal for a local-papers
assistant, not for one connected to the web.
"""
import argparse
import json
import os
import random
import shutil
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from eval.make_gold import read_jsonl

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
SAMPLE = HERE / "frontier_sample.jsonl"
RAW = RESULTS / "frontier_raw.jsonl"
TOOLS = "WebSearch,WebFetch"

# Seeded shuffle (seed 0), at most 2 questions per paper, taken in order. Skipped by hand: questions
# about one particular study that never say which ("the researchers", "the proposed method"), since
# only an assistant that already holds the 50 papers could know what they refer to.
SKIP = {"gold": {7, 54, 52, 41, 86, 76}, "v2": {24, 16, 29, 96, 98, 76}}


def make_sample(n=15, n_oos=10, seed=0):
    out = []
    for name, file in (("gold", "gold.jsonl"), ("v2", "gold_v2.jsonl")):
        rows = read_jsonl(HERE / file)
        order = list(range(len(rows)))
        random.Random(seed).shuffle(order)
        per_paper, picked = {}, []
        for i in order:
            pid = rows[i]["paper_id"]
            if per_paper.get(pid, 0) >= 2:
                continue
            per_paper[pid] = per_paper.get(pid, 0) + 1
            if i not in SKIP[name]:
                picked.append({"kind": "in", "set": name, "row": i, **{k: rows[i].get(k) for k in
                               ("question", "answer", "paper_id", "type")}})
            if len(picked) == n:
                break
        out += picked
    oos = read_jsonl(HERE / "oos_questions.jsonl")
    for kind in ("near_miss", "unrelated"):
        rows = [r for r in oos if r["kind"] == kind]
        out += [{"kind": "oos", "set": "oos", "oos_kind": kind, "question": r["question"]}
                for r in random.Random(seed).sample(rows, n_oos // 2)]
    SAMPLE.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in out))
    print(f"{len(out)} questions -> {SAMPLE}")


def claude_bin() -> str:
    if os.getenv("CLAUDE_BIN"):
        return os.environ["CLAUDE_BIN"]
    found = shutil.which("claude")
    if not found:
        raise SystemExit("claude not on PATH; set CLAUDE_BIN")
    return found


def ask_claude(row: dict, model: str) -> dict:
    # Not fully isolated: the CLI always puts the account's email in the model's context, and no flag
    # removes it (2.1.358). Check answers for personal references before scoring or sharing them.
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDECODE", "CLAUDE_CODE_"))}
    t0 = time.time()
    with tempfile.TemporaryDirectory(prefix="frontier_") as cwd:
        p = subprocess.run(
            [claude_bin(), "-p", row["question"], "--model", model, "--tools", TOOLS,
             "--allowedTools", TOOLS, "--strict-mcp-config", "--setting-sources", "",
             "--disable-slash-commands", "--no-session-persistence",
             "--output-format", "stream-json", "--verbose"],
            cwd=cwd, env=env, capture_output=True, text=True, timeout=900, stdin=subprocess.DEVNULL)
    events = [json.loads(l) for l in p.stdout.splitlines() if l.startswith("{")]
    init = next((e for e in events if e.get("subtype") == "init"), {})
    result = next((e for e in events if e.get("type") == "result"), {})
    calls = [{"tool": b["name"], "input": b["input"]} for e in events if e.get("type") == "assistant"
             for b in e["message"]["content"] if b.get("type") == "tool_use"]
    ok = bool(result) and not result.get("is_error")
    return {**row, "ok": ok, "answer": result.get("result", ""), "latency": time.time() - t0,
            "tool_calls": calls, "urls": [c["input"]["url"] for c in calls if c["tool"] == "WebFetch"],
            "tools_available": init.get("tools"), "mcp_servers": init.get("mcp_servers"),
            "models": sorted(result.get("modelUsage") or {}), "main_model": init.get("model"),
            "cli_version": init.get("claude_code_version"), "num_turns": result.get("num_turns"),
            "cost_usd_equiv": result.get("total_cost_usd"), "date": time.strftime("%Y-%m-%d"),
            "error": None if ok else (result.get("result") or p.stderr)[-500:]}


def run(limit: int, workers: int, model: str):
    done = {r["question"] for r in read_jsonl(RAW)} if RAW.exists() else set()
    todo = [r for r in read_jsonl(SAMPLE) if r["question"] not in done][:limit]
    print(f"{len(done)} done, running {len(todo)}")
    failed = False
    allowed = set(TOOLS.split(","))
    with ThreadPoolExecutor(workers) as ex:
        futs = [ex.submit(ask_claude, r, model) for r in todo]
        for fut in as_completed(futs):
            if fut.cancelled():
                continue
            r = fut.result()
            assert set(r["tools_available"] or []) <= allowed and not r["mcp_servers"], "not isolated"
            assert {c["tool"] for c in r["tool_calls"]} <= allowed, "unexpected tool used"
            if r["ok"]:
                with open(RAW, "a") as f:
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")
            else:                       # usage limit or similar: start nothing new, keep what finished
                failed = True
                for other in futs:
                    other.cancel()
            print(f"{'ok ' if r['ok'] else 'ERR'} {r['latency']:5.0f}s {len(r['tool_calls'])} calls  "
                  f"{r['question'][:80]}  {r['error'] or ''}", flush=True)
    if failed:
        raise SystemExit("stopped on an error (usage limit?); rerun to resume")


def export():
    """The scored records in answer_eval's format, for both systems."""
    raw = [r for r in read_jsonl(RAW) if r["kind"] == "in"]
    gold = {r["question"]: r["answer"] for r in read_jsonl(SAMPLE) if r["kind"] == "in"}
    recs = [{"kind": "in", "question": r["question"], "answer": r["answer"],
             "gold_answer": gold[r["question"]], "paper_id": r["paper_id"], "type": r["type"], "set": r["set"],
             "tools_used": [c["tool"] for c in r["tool_calls"]], "sources": r["urls"], "latency": r["latency"],
             "cited": int(r["paper_id"] in r["answer"]), "routed_local": False} for r in raw]
    (RESULTS / "frontier_answers.json").write_text(json.dumps(
        {"meta": {"label": "frontier", "answer_model": raw[0]["main_model"], "tools": TOOLS,
                  "cli_version": raw[0]["cli_version"], "date": raw[0]["date"]}, "records": recs}, indent=1))
    local = {}
    for label in ("E_new_t50", "E_new_t50_v2"):
        d = json.loads((RESULTS / f"{label}_answers.json").read_text())
        local.update({r["question"]: r for r in d["records"] if r["kind"] == "in"})
    rows = [local[r["question"]] for r in recs]
    (RESULTS / "local_t50_sample_answers.json").write_text(json.dumps(
        {"meta": {**d["meta"], "label": "local_t50_sample", "from": "E_new_t50 + E_new_t50_v2"},
         "records": rows}, indent=1))
    print(f"exported {len(recs)} scored questions for both systems")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["sample", "run", "export"])
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--workers", type=int, default=5)
    ap.add_argument("--model", default="opus")
    a = ap.parse_args()
    if a.cmd == "sample":
        make_sample()
    elif a.cmd == "run":
        run(a.limit, a.workers, a.model)
    else:
        export()
