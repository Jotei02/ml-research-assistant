# kaggle_runs/jobs/make_phaseE2.py
"""Writes phaseE2.json: what Phase E's 12 h session cut off, plus latency and the guard check.
Gate threshold 0.6322 = best-F1 from E_routing_t28 (same index and reranker).
  python -m kaggle_runs.jobs.make_phaseE2
"""
import json
from pathlib import Path

NEW = {"SEARCH": "hybrid", "RERANKER_MODEL": "BAAI/bge-reranker-v2-m3",
       "CHROMA_DIR": "data/chroma_t28", "LOCAL_MIN_SCORE": "0.6322"}
jobs = [
    {"name": "pull_models", "cmd": "ollama pull qwen3-embedding && ollama pull qwen3.6:27b "
                                   "&& ollama pull gemma4:26b && ollama pull qwen3:4b"},
    {"name": "index_t50", "cmd": "python -m kaggle_runs.chunks_io import --src data/chunks_tables50.json --dst data/chroma_t50"},
    {"name": "index_t28", "cmd": "python -m kaggle_runs.chunks_io subset --src data/chroma_t50 --dst data/chroma_t28 --ids data/corpus_v1.txt"},
    # small answer model (the README quick-try model)
    {"name": "E_4b_t28", "env": {**NEW, "OLLAMA_MODEL": "qwen3:4b"},
     "cmd": "python -m eval.answer_eval --label E_4b_t28 --workers 4"},
    # latency: one question at a time, so nothing queues behind another request
    {"name": "E_latency_t28", "env": NEW,
     "cmd": "python -m eval.answer_eval --label E_latency_t28 --workers 1 --limit 30"},
    # guard check: guard off, but every answer's unverified numbers are recorded
    {"name": "E_guardoff2_t28", "env": {**NEW, "NUMERIC_GUARD": "0"},
     "cmd": "python -m eval.answer_eval --label E_guardoff2_t28 --workers 4"},
]
Path(__file__).with_name("phaseE2.json").write_text(json.dumps(jobs, indent=1))
print(f"{len(jobs)} jobs -> phaseE2.json")
