# eval/gate_eval.py
"""Compare routing gates on gold (should pass) vs oos_questions (should block).

  python -m eval.gate_eval --label X [--limit 60]
Gate "score": best rerank score >= LOCAL_MIN_SCORE. Gate "llm": llm_answerable(top-5).
"""
import argparse, json
from concurrent.futures import ThreadPoolExecutor
from eval.make_gold import read_jsonl, GOLD
from eval.routing_eval import OOS
from eval.retrieval_eval import RESULTS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--limit", type=int, default=60)
    args = ap.parse_args()
    from retrieval.retriever import retrieve, llm_answerable, LOCAL_MIN_SCORE
    gold = read_jsonl(GOLD)[:args.limit]
    oos = read_jsonl(OOS)
    qs = [(r["question"], 1, "in") for r in gold] + [(r["question"], 0, r["kind"]) for r in oos]
    chunks = [retrieve(q) for q, _, _ in qs]
    with ThreadPoolExecutor(6) as ex:
        llm = list(ex.map(lambda a: llm_answerable(*a), [(q, c) for (q, _, _), c in zip(qs, chunks)]))
    score = [bool(c) and c[0].rerank_score >= LOCAL_MIN_SCORE for c in chunks]
    out = {}
    for name, pred in [("score", score), ("llm", llm)]:
        tp = sum(p and y for p, (_, y, _) in zip(pred, qs))
        fp = sum(p and not y for p, (_, y, _) in zip(pred, qs))
        fn = sum((not p) and y for p, (_, y, _) in zip(pred, qs))
        oos_block = {k: round(sum((not p) for p, (_, y, kk) in zip(pred, qs) if kk == k) /
                              max(1, sum(1 for _, _, kk in qs if kk == k)), 3)
                     for k in ("near_miss", "unrelated")}
        out[name] = {"in_pass_rate(recall)": round(tp / (tp + fn), 3),
                     "precision": round(tp / max(1, tp + fp), 3),
                     "oos_blocked": round(1 - fp / len(oos), 3), **{f"blocked_{k}": v for k, v in oos_block.items()}}
    out["leaks_llm"] = [q for p, (q, y, _) in zip(llm, qs) if p and not y]
    out["false_blocks_llm"] = [q for p, (q, y, _) in zip(llm, qs) if (not p) and y]
    (RESULTS / f"{args.label}_gate.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
