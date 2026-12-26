# kaggle_runs/launch.py
"""Run GPU jobs on Kaggle from the laptop (no local GPU).

  python -m kaggle_runs.launch push kaggle_runs/jobs/smoke.json   # package repo, upload, start
  python -m kaggle_runs.launch status
  python -m kaggle_runs.launch fetch                              # results -> eval/results/

The repo (tracked + untracked-but-not-ignored files, saved eval results, and the chunk
export of the index) travels INSIDE a private script kernel as a base64 tar.gz (~2 MB), so no
Kaggle dataset is needed (dataset creation via the API failed silently, 2026-12-23). The kernel
rebuilds the index on the GPU from the chunks and runs the job list (kernel_main.py).
Auth: KAGGLE_API_TOKEN from the env or ~/.kaggle/kaggle.json.
"""
import base64
import gzip
import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
KERNEL_SLUG = os.getenv("KERNEL_SLUG", "mlra-jobs")   # set another name to run two sessions side by side
# Not tracked in git, but the jobs need them. Indexes go as chunk exports (see chunks_io.py).
# Only the saved results a job reads: Kaggle rejects kernel sources over ~1 MB (400 on push).
EXTRA = [f"eval/results/{n}.json" for n in ("baseline_timed_r1_answers", "E_new_t28_answers",
                                            "F_default_t50_answers", "E_4b_t28_stripped_src")]
MAX_KERNEL_BYTES = 950_000
CHUNK_EXPORTS = {"data/chroma": "data/chunks_export.json.gz"}
# Further chunk exports (from ingestion/rechunk.py) sent along when present. They are
# packed as plain JSON in a tar.xz: the exports share most of their text, and xz
# compresses across files, which keeps several indexes under the ~1 MB kernel limit.
SHIP_EXPORTS = ["data/chunks_tables50.json.gz", "data/chunks_control50.json.gz",
                "data/chunks_dup50.json.gz"]   # 28-paper indexes: chunks_io subset (nested corpus)
STAGE = Path(tempfile.gettempdir()) / "mlra_kaggle"


def kenv() -> dict:
    env = dict(os.environ)
    if "KAGGLE_API_TOKEN" not in env:
        tok = Path.home() / ".kaggle" / "kaggle.json"
        env["KAGGLE_API_TOKEN"] = json.loads(tok.read_text())["KAGGLE_API_TOKEN"]
    return env


def kaggle(*args, check=True) -> str:
    exe = shutil.which("kaggle") or str(Path(sys.executable).parent / "kaggle")
    p = subprocess.run([exe, *args], capture_output=True, text=True, env=kenv())
    if check and p.returncode:
        raise SystemExit(f"kaggle {' '.join(args)} failed:\n{p.stdout}\n{p.stderr}")
    return p.stdout + p.stderr


def username() -> str:
    for line in kaggle("config", "view").splitlines():
        if "username:" in line:
            return line.split(":", 1)[1].strip()
    raise SystemExit("could not read the Kaggle username")


def repo_files() -> list[str]:
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [f for f in out.splitlines() if (ROOT / f).is_file()]


def package(jobs_text: str) -> bytes:
    """The repo plus only the chunk exports this job list mentions (size limit)."""
    from kaggle_runs.chunks_io import export
    exports = [e for e in list(CHUNK_EXPORTS.values()) + SHIP_EXPORTS if e[:-3] in jobs_text]
    for src, out in CHUNK_EXPORTS.items():
        if out not in exports:
            continue
        print(f"exported {export(str(ROOT / src), str(ROOT / out))} chunks from {src}")
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:xz", preset=9) as t:
        for f in repo_files():
            if f.endswith((".pdf", ".json.gz", ".gif")):
                continue
            t.add(ROOT / f, arcname=f)
        for extra in EXTRA:
            if (ROOT / extra).exists():
                t.add(ROOT / extra, arcname=extra)
        for exp in exports:
            if (ROOT / exp).exists():          # ship decompressed: xz shares text across files
                raw = gzip.decompress((ROOT / exp).read_bytes())
                info = tarfile.TarInfo(exp[:-3])  # data/x.json.gz -> data/x.json
                info.size = len(raw)
                t.addfile(info, io.BytesIO(raw))
    return buf.getvalue()


def push(jobs_file: str):
    jobs = json.loads(Path(jobs_file).read_text())
    user = username()
    blob = package(json.dumps(jobs))
    print(f"packaged {len(blob) / 1e6:.1f} MB")
    k = STAGE / "kernel"
    shutil.rmtree(k, ignore_errors=True)
    k.mkdir(parents=True)
    src = (HERE / "kernel_main.py").read_text()
    assert "JOBS = []" in src and 'REPO_B64 = ""' in src
    src = src.replace("JOBS = []", "JOBS = " + json.dumps(jobs, indent=1), 1)
    src = src.replace('REPO_B64 = ""', 'REPO_B64 = "' + base64.b64encode(blob).decode() + '"', 1)
    if len(src.encode()) > MAX_KERNEL_BYTES:
        raise SystemExit(f"kernel source is {len(src.encode()) / 1e6:.2f} MB; Kaggle's limit is "
                         "about 1 MB. Trim EXTRA or split the chunk export.")
    (k / "kernel.py").write_text(src)
    (k / "kernel-metadata.json").write_text(json.dumps({
        "id": f"{user}/{KERNEL_SLUG}", "title": KERNEL_SLUG, "code_file": "kernel.py",
        "language": "python", "kernel_type": "script", "is_private": True,
        "enable_gpu": True, "enable_internet": True,
        "dataset_sources": [], "competition_sources": [], "kernel_sources": []}))
    print(kaggle("kernels", "push", "-p", str(k), "--accelerator", "NvidiaTeslaT4"))
    print(f"started {len(jobs)} jobs from {jobs_file}")


def status():
    print(kaggle("kernels", "status", f"{username()}/{KERNEL_SLUG}", check=False))


def fetch():
    out = STAGE / "output"
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    print(kaggle("kernels", "output", f"{username()}/{KERNEL_SLUG}", "-p", str(out), check=False)[-500:])
    res = out / "results"
    if res.exists():
        files = [f for f in res.iterdir() if f.is_file()]
        for f in files:
            shutil.copy2(f, ROOT / "eval" / "results" / f.name)
        print(f"copied {len(files)} result files into eval/results/")
    logs = ROOT / "eval" / "results" / "kaggle_logs" / time.strftime("%Y%m%d_%H%M")
    logs.mkdir(parents=True, exist_ok=True)
    for f in list(out.glob("*.log")) + list(out.glob("*.json")) + list((out / "logs").glob("*.log")):
        shutil.copy2(f, logs / f.name)
    for d in out.glob("data__*"):   # index dirs a job kept
        dst = ROOT / d.name.replace("__", "/")
        shutil.copytree(d, dst, dirs_exist_ok=True)
        print(f"restored {dst}")
    log = out / "jobs_log.json"
    if log.exists():
        for j in json.loads(log.read_text()):
            print(f"[{j['rc']}] {j['name']} ({j.get('s')}s)")
    print(f"logs in {logs}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "push" and len(sys.argv) == 3:
        push(sys.argv[2])
    elif cmd == "status":
        status()
    elif cmd == "fetch":
        fetch()
    else:
        raise SystemExit(__doc__)
