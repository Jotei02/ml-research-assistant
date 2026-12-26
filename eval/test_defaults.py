# eval/test_defaults.py
"""The shipped defaults are the measured best config, and arXiv abstracts keep their own
scorer. Models are mocked: nothing is downloaded or loaded."""
import json
import os
import subprocess
import sys

import retrieval.retriever as r

_VARS = ("SEARCH", "RERANKER_MODEL", "LOCAL_MIN_SCORE")


def _config(**env):
    """SEARCH, reranker and gate as a fresh process sees them."""
    clean = {k: v for k, v in os.environ.items() if k not in _VARS}
    code = ("import json, retrieval.retriever as r;"
            "print(json.dumps([r.SEARCH, r.RERANKER_MODEL_NAME, r.LOCAL_MIN_SCORE]))")
    out = subprocess.run([sys.executable, "-c", code], env={**clean, **env},
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out.splitlines()[-1])


def test_shipped_default():
    assert _config() == ["hybrid", "BAAI/bge-reranker-v2-m3", 0.6322]


def test_no_reranker_is_the_previous_default():
    # hybrid without a reranker gives RRF scores that a cosine gate would always block
    assert _config(RERANKER_MODEL="none") == ["dense", "none", 0.66]


def test_abstracts_always_use_ms_marco(monkeypatch):
    loaded = []

    class Fake:
        def __init__(self, name):
            self.name = name

        def predict(self, pairs):
            import numpy as np
            return np.array([8.0 if "ms-marco" in self.name else 0.9] * len(pairs))

    monkeypatch.setattr(r, "_cross_encoders", {})
    monkeypatch.setattr(r, "_load_cross_encoder", lambda name, **k: loaded.append(name) or Fake(name))
    assert r.score_abstracts("q", ["a", "b"]) == [8.0, 8.0]
    assert loaded == ["cross-encoder/ms-marco-MiniLM-L-6-v2"]
    assert r.score_pairs("q", ["a"], model="BAAI/bge-reranker-v2-m3") == [0.9]
