# kaggle_runs/jobs/make_phaseD.py
"""Writes phaseD.json: Phase D retrieval matrix + corpus-v2 gold, one Kaggle push.

Every retrieval run uses --k 12, so Hit@3/5/8/12 (the top-k sweep) come from the same run.
Indexes: tables/control chunking x 28/50 papers (nested), plus bge-m3 embeddings.
  python -m kaggle_runs.jobs.make_phaseD
"""
import json
from pathlib import Path

BGE_RERANK = "BAAI/bge-reranker-v2-m3"
MS_RERANK = "cross-encoder/ms-marco-MiniLM-L-6-v2"
GOLDS = {"gold": None, "tabq": "eval/gold_tables.jsonl", "v2": "eval/gold_v2.jsonl"}

jobs = [{"name": "pull_models",
         "cmd": "ollama pull qwen3-embedding && ollama pull bge-m3 && ollama pull qwen3.6:27b "
                "&& ollama pull gemma4:26b && ollama pull gpt-oss:20b"}]
# 50-paper indexes are embedded; the 28-paper ones copy their embeddings (chunks_io subset):
# the corpus is nested, so the 28 papers' chunks are identical in both.
for kind, src in (("t", "tables50"), ("c", "control50"), ("d", "dup50")):
    # d = control chunks + each table again as its own chunk (Phase B: table-only chunks
    # lost 9/20 table questions; this keeps the prose context AND the table chunk)
    jobs.append({"name": f"index_{kind}50",
                 "cmd": f"python -m kaggle_runs.chunks_io import --src data/chunks_{src}.json --dst data/chroma_{kind}50"})
    jobs.append({"name": f"index_{kind}28",
                 "cmd": f"python -m kaggle_runs.chunks_io subset --src data/chroma_{kind}50 --dst data/chroma_{kind}28 --ids data/corpus_v1.txt"})
jobs.append({"name": "index_t50_bgem3", "env": {"EMBED_MODEL": "bge-m3"},
             "cmd": "python -m kaggle_runs.chunks_io import --src data/chunks_tables50.json --dst data/chroma_t50_bgem3"})
jobs.append({"name": "index_t28_bgem3",
             "cmd": "python -m kaggle_runs.chunks_io subset --src data/chroma_t50_bgem3 --dst data/chroma_t28_bgem3 --ids data/corpus_v1.txt"})

# corpus-v2 gold: questions on the 22 new papers only, kept if both judges keep
jobs += [
    {"name": "gold_v2_generate",
     "cmd": "python -m eval.make_gold --set v2 generate --chroma-dir data/chroma_t50 "
            "--papers data/corpus_v2.txt --max-total 120 --per-chunk 2 --workers 4"},
    {"name": "gold_v2_judge",
     "cmd": "python -m eval.make_gold --set v2 judge --models gemma4:26b,gpt-oss:20b"},
    {"name": "gold_v2_save", "cmd": "cp eval/gold_v2.jsonl eval/gold_v2_candidates.jsonl eval/results/"},
]

configs = {                      # name: env
    "dense": {},
    "hybrid": {"SEARCH": "hybrid"},
    "msmarco": {"RERANKER_MODEL": MS_RERANK},
    "bge": {"RERANKER_MODEL": BGE_RERANK},
    "hybrid_bge": {"SEARCH": "hybrid", "RERANKER_MODEL": BGE_RERANK},
    "nocap": {"MAX_PER_SECTION": "99"},
}


def retr(label, index, gold, env):
    g = f" --gold {GOLDS[gold]}" if GOLDS[gold] else ""
    return {"name": f"r_{label}", "env": env,
            "cmd": f"python -m eval.retrieval_eval --label D_{label} --chroma-dir data/chroma_{index} --k 12{g}"}


for size in ("28", "50"):
    golds = ["gold", "tabq"] + (["v2"] if size == "50" else [])
    for gold in golds:
        for cfg, env in configs.items():
            jobs.append(retr(f"t{size}_{cfg}_{gold}", f"t{size}", gold, env))
        jobs.append(retr(f"c{size}_dense_{gold}", f"c{size}", gold, {}))
        jobs.append(retr(f"d{size}_dense_{gold}", f"d{size}", gold, {}))
        jobs.append(retr(f"d{size}_hybrid_{gold}", f"d{size}", gold, {"SEARCH": "hybrid"}))
        jobs.append(retr(f"t{size}_bgem3_{gold}", f"t{size}_bgem3", gold, {"EMBED_MODEL": "bge-m3"}))

# gate drift: does the score threshold calibrated at 28 papers still hold at 50?
for size in ("28", "50"):
    jobs.append({"name": f"routing_t{size}", "env": {"CHROMA_DIR": f"data/chroma_t{size}", "RERANKER_MODEL": "none"},
                 "cmd": f"python -m eval.routing_eval --label D_routing_t{size} --chroma-dir data/chroma_t{size}"})

# These runs predate the hybrid + bge default, so pin the default they were measured against.
for j in jobs:
    j["env"] = {"SEARCH": "dense", "RERANKER_MODEL": "none", **j.get("env", {})}

Path(__file__).with_name("phaseD.json").write_text(json.dumps(jobs, indent=1))
print(f"{len(jobs)} jobs -> phaseD.json")
