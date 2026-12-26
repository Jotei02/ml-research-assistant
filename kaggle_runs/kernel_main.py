# kaggle_runs/kernel_main.py
"""Runs on Kaggle (GPU T4 x2, internet on). Pushed by kaggle_runs/launch.py, which fills in
JOBS (the job list) and REPO_B64 (the repo as a base64 tar.xz: code, gold sets, saved results
and the chunk export; no Kaggle dataset needed). Indexes are rebuilt on the GPU from the
chunk export by a job (kaggle_runs/chunks_io.py).

Sets up Ollama (one model loaded at a time, models on scratch disk), installs the repo's
pinned dependencies, runs each job in order (a failed job doesn't stop the rest), and
copies eval/results + a job log to /kaggle/working, which launch.py --fetch downloads.
"""
import base64
import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
import time
from pathlib import Path

JOBS = []  # replaced by launch.py: list of {"name": str, "cmd": str, "env": {..}, "keep": [dirs]}
REPO_B64 = ""  # replaced by launch.py

OUT = Path("/kaggle/working")
REPO = Path("/kaggle/temp/repo") if Path("/kaggle/temp").exists() else Path("/tmp/repo")
MODELS = REPO.parent / "ollama-models"
LOG = []


def sh(cmd, env=None, check=False, log_to=None):
    t0 = time.time()
    full_env = {**os.environ, **(env or {})}
    with open(log_to, "a") if log_to else open(os.devnull, "w") as f:
        p = subprocess.run(cmd, shell=True, cwd=REPO if REPO.exists() else None,
                           env=full_env, stdout=f if log_to else None,
                           stderr=subprocess.STDOUT if log_to else None, text=True)
    if check and p.returncode:
        raise RuntimeError(f"failed ({p.returncode}): {cmd}")
    return p.returncode, round(time.time() - t0, 1)


def setup():
    print(subprocess.run("nvidia-smi --query-gpu=name,memory.total --format=csv; df -h / /kaggle/temp /tmp 2>/dev/null",
                         shell=True, capture_output=True, text=True).stdout)
    REPO.mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(base64.b64decode(REPO_B64)), mode="r:xz") as t:
        t.extractall(REPO)
    setup_log = OUT / "setup.log"
    sh("(apt-get install -y -qq zstd || (apt-get update -qq && apt-get install -y -qq zstd))", check=True, log_to=setup_log)
    sh("curl -fsSL https://ollama.com/install.sh | sh", check=True, log_to=setup_log)
    MODELS.mkdir(parents=True, exist_ok=True)
    env = {"OLLAMA_MODELS": str(MODELS), "OLLAMA_MAX_LOADED_MODELS": "2",   # embedder + answer model; 1 swapped them per question (+19 s, run 4)
           "OLLAMA_NUM_PARALLEL": "4", "OLLAMA_KEEP_ALIVE": "30m"}
    os.environ.update(env)
    subprocess.Popen("ollama serve", shell=True, env={**os.environ},
                     stdout=open(OUT / "ollama.log", "w"), stderr=subprocess.STDOUT)
    time.sleep(5)
    # Kaggle images ship torch with CUDA; install everything else at the pinned versions.
    req = [l for l in (REPO / "requirements-frozen.txt").read_text().splitlines()
           if l and not l.startswith(("torch==", "torchvision==", "torchaudio==", "nvidia", "triton", "cuda-"))]
    (REPO / "req-kaggle.txt").write_text("\n".join(req) + "\n")
    # Keep the image's own torch stack: an upgraded torch breaks the image's torchvision,
    # and then transformers can't import PreTrainedModel (run 2). Pinning torch as a
    # constraint made pip's resolver give up (run 3, resolution-too-deep). The frozen list
    # is already a full dependency closure, so install it as-is without resolving; the only
    # torch requirement in it is sentence-transformers' torch>=2.2.
    sh(f"{sys.executable} -m pip install -q --no-deps -r req-kaggle.txt",
       check=True, log_to=setup_log)
    # Fail in setup, not in every job, if the stack is still broken.
    sh(f"{sys.executable} -c 'from sentence_transformers import SentenceTransformer, CrossEncoder'",
       check=True, log_to=setup_log)


def main():
    t_start = time.time()
    try:
        setup()
        LOG.append({"name": "setup", "rc": 0, "s": round(time.time() - t_start, 1)})
    except Exception as e:  # noqa: BLE001
        LOG.append({"name": "setup", "rc": 1, "error": str(e)})
        (OUT / "jobs_log.json").write_text(json.dumps(LOG, indent=2))
        raise
    for job in JOBS:
        log_file = OUT / "logs" / f"{job['name']}.log"
        log_file.parent.mkdir(exist_ok=True)
        cmd = job["cmd"].replace("python ", f"{sys.executable} ", 1) if job["cmd"].startswith("python ") else job["cmd"]
        rc, secs = sh(cmd, env=job.get("env"), log_to=log_file)
        LOG.append({"name": job["name"], "cmd": job["cmd"], "rc": rc, "s": secs})
        print(f"[{rc}] {job['name']} ({secs}s)", flush=True)
        (OUT / "jobs_log.json").write_text(json.dumps(LOG, indent=2))
        # copy results after every job, so a timeout still leaves what finished
        if (REPO / "eval" / "results").exists():
            shutil.copytree(REPO / "eval" / "results", OUT / "results", dirs_exist_ok=True)
    for extra in job_artifacts():
        if (REPO / extra).exists():
            shutil.copytree(REPO / extra, OUT / extra.replace("/", "__"), dirs_exist_ok=True)


def job_artifacts():
    """Index dirs a job built (e.g. data/chroma_v2), declared with "keep" in the job."""
    return sorted({k for j in JOBS for k in j.get("keep", [])})


if __name__ == "__main__":
    main()
