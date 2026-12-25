# kaggle_runs/jobs/make_phaseE.py
"""Writes phaseE.json: end-to-end runs under the Phase D default, in priority order
(a Kaggle timeout keeps what finished first).

Phase D default: hybrid search (dense + BM25, RRF) + bge-reranker-v2-m3, table-aware chunks.
Each answer run takes its gate threshold from a routing run with the same index and reranker.
  python -m kaggle_runs.jobs.make_phaseE
"""
import json
from pathlib import Path

NEW = {"SEARCH": "hybrid", "RERANKER_MODEL": "BAAI/bge-reranker-v2-m3"}
jobs = [{"name": "pull_models",
         "cmd": "ollama pull qwen3-embedding && ollama pull qwen3.6:27b && ollama pull gemma4:26b "
                "&& ollama pull qwen3:4b"}]
for kind, src in (("t", "tables50"), ("c", "control50"), ("d", "dup50")):
    jobs.append({"name": f"index_{kind}50",
                 "cmd": f"python -m kaggle_runs.chunks_io import --src data/chunks_{src}.json --dst data/chroma_{kind}50"})
    jobs.append({"name": f"index_{kind}28",
                 "cmd": f"python -m kaggle_runs.chunks_io subset --src data/chroma_{kind}50 --dst data/chroma_{kind}28 --ids data/corpus_v1.txt"})

# chunking under the new default (retrieval only; cheap)
golds = {"gold": "", "tabq": " --gold eval/gold_tables.jsonl", "v2": " --gold eval/gold_v2.jsonl"}
for kind in "tcd":
    for size in ("28", "50"):
        for g, flag in golds.items():
            if g == "v2" and size == "28":
                continue
            jobs.append({"name": f"r_{kind}{size}_hybrid_bge_{g}", "env": NEW,
                         "cmd": f"python -m eval.retrieval_eval --label E_{kind}{size}_hybrid_bge_{g} "
                                f"--chroma-dir data/chroma_{kind}{size} --k 12{flag}"})

# gate calibration for the new reranker, per corpus size
for size in ("28", "50"):
    jobs.append({"name": f"routing_t{size}", "env": {**NEW, "CHROMA_DIR": f"data/chroma_t{size}"},
                 "cmd": f"python -m eval.routing_eval --label E_routing_t{size} --chroma-dir data/chroma_t{size}"})


def e2e(label, size, env=None, extra=""):
    return {"name": label, "env": {**NEW, "CHROMA_DIR": f"data/chroma_t{size}", **(env or {})},
            "cmd": f"python -m eval.answer_eval --label {label} --gate-from E_routing_t{size} --workers 4{extra}"}


jobs += [
    e2e("E_new_t28", "28"),                                           # new default vs old (baseline_timed_r1)
    e2e("E_new_t28_tabq", "28", extra=" --gold eval/gold_tables.jsonl --no-oos"),
    e2e("E_new_t50", "50"),                                           # scale point: 28 -> 50 papers
    e2e("E_new_t50_v2", "50", extra=" --gold eval/gold_v2.jsonl --no-oos"),
    e2e("E_guardoff_t28", "28", {"NUMERIC_GUARD": "0"}),             # what the numeric guard is worth
    e2e("E_4b_t28", "28", {"OLLAMA_MODEL": "qwen3:4b"}),              # small answer model
]
Path(__file__).with_name("phaseE.json").write_text(json.dumps(jobs, indent=1))
print(f"{len(jobs)} jobs -> phaseE.json")
