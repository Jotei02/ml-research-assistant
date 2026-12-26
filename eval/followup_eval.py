# eval/followup_eval.py
"""Do follow-up questions work? For each pair in eval/followups.jsonl, ask turn 2 with the
conversation (memory) and without it (control), and check whether the gold paper is cited.

  python -m eval.followup_eval
"""
import os
os.environ["AUTO_FETCH"] = "0"   # benchmark index must not change during an eval

import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from eval.make_gold import read_jsonl
from eval.retrieval_eval import RESULTS

PAIRS = Path(__file__).resolve().parent / "followups.jsonl"


def run(p):
    from agent.agent import ask
    t1 = ask(p["turn1"])
    with_mem = ask(p["turn2"], history=[(p["turn1"], t1["answer"])])
    no_mem = ask(p["turn2"])
    cited = lambda r: int(p["paper_id"] in {s.get("paper_id") for s in r["sources"]})
    return {"turn2": p["turn2"], "search_query": with_mem["search_query"],
            "cited_with_memory": cited(with_mem), "cited_without_memory": cited(no_mem)}


def main():
    from retrieval.retriever import retrieve
    retrieve("warm-up")
    pairs = read_jsonl(PAIRS)
    with ThreadPoolExecutor(5) as ex:
        rows = list(ex.map(run, pairs))
    summ = {k: sum(r[k] for r in rows) / len(rows) for k in ("cited_with_memory", "cited_without_memory")}
    (RESULTS / "followups.json").write_text(json.dumps({"summary": summ, "rows": rows}, indent=1))
    for r in rows:
        print(f"{r['cited_with_memory']} / {r['cited_without_memory']}  {r['turn2']}  ->  {r['search_query']}")
    print(json.dumps(summ))


if __name__ == "__main__":
    main()
