# kaggle_runs/jobs/make_phaseF.py
"""Writes phaseF1.json and phaseF2.json: the shipped configuration, confirmed on the 50-paper index, in priority
order. No SEARCH / RERANKER_MODEL / LOCAL_MIN_SCORE / NUMERIC_GUARD here on purpose: the
runs must use the code's defaults, which is what a user gets.
  python -m kaggle_runs.jobs.make_phaseF
"""
import json
from pathlib import Path

ENV = {"CHROMA_DIR": "data/chroma_t50"}
jobs = [
    {"name": "pull_models", "cmd": "ollama pull qwen3-embedding && ollama pull qwen3.6:27b && ollama pull gemma4:26b"},
    # Claude Code answers were collected on the laptop; only the judging needs a GPU
    {"name": "frontier_judge", "cmd": "python -m eval.answer_eval --label frontier_judged "
                                      "--rejudge eval/results/frontier_answers.json"},
    {"name": "index_t50", "cmd": "python -m kaggle_runs.chunks_io import --src data/chunks_tables50.json --dst data/chroma_t50"},
    {"name": "gating_test", "env": ENV, "cmd": "python -m pytest -q eval/test_gating.py"},
    {"name": "F_default_t50", "env": ENV, "cmd": "python -m eval.answer_eval --label F_default_t50 --workers 4"},
    {"name": "F_followup", "env": ENV, "cmd": "python -m eval.followup_eval"},
    # slow, so last and small
    {"name": "F_think_t50", "env": {**ENV, "OLLAMA_THINK": "1"},
     "cmd": "python -m eval.answer_eval --label F_think_t50 --workers 4 --limit 20 --no-oos"},
]
# Two sessions side by side: the second only needs the setup jobs plus the follow-ups and thinking.
SECOND = {"F_followup", "F_think_t50"}
SETUP = {"pull_models", "index_t50"}
for name, keep in (("phaseF1", lambda n: n not in SECOND), ("phaseF2", lambda n: n in SECOND | SETUP)):
    part = [j for j in jobs if keep(j["name"])]
    Path(__file__).with_name(f"{name}.json").write_text(json.dumps(part, indent=1))
    print(f"{len(part)} jobs -> {name}.json")
