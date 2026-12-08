# eval/test_gating.py  -- needs the index + Ollama: python -m pytest eval/test_gating.py
"""Routing gate on the 28-paper corpus with the default config
(qwen3-embedding, cosine gate LOCAL_MIN_SCORE=0.66). Scores observed 2026-12-06 in comments."""
import pytest

from retrieval.retriever import retrieve, LOCAL_MIN_SCORE

SHOULD_PASS = [
    "difference between PAT and PTT",                            # 0.76
    "BCG heartbeat detection with deep learning",                # 0.78 (BCG is in-corpus now)
    "which PPG fiducial point was used for pulse arrival time",  # 0.79
    "how is the ECG R-peak detected",                            # 0.87
]
SHOULD_BLOCK = [
    "what is the capital of France",                  # 0.49 unrelated
    "how many planets are in our solar system?",      # 0.44 unrelated
    "EEG seizure detection with deep learning",       # 0.59 near miss
    "how does surface EMG measure muscle fatigue",    # 0.44 near miss
]
# Known limitation: topical near misses score like in-corpus questions (similarity is not answerability).
KNOWN_LEAKS = ["how is blood glucose estimated non-invasively from PPG"]   # 0.85


def best(q):
    r = retrieve(q, min_score=None)
    return r[0].rerank_score if r else float("-inf")


@pytest.mark.parametrize("q", SHOULD_PASS)
def test_in_corpus_passes(q):
    assert best(q) >= LOCAL_MIN_SCORE


@pytest.mark.parametrize("q", SHOULD_BLOCK)
def test_out_of_corpus_blocked(q):
    assert best(q) < LOCAL_MIN_SCORE


@pytest.mark.xfail(reason="near miss: topically similar but unanswerable; see README finding 2", strict=True)
@pytest.mark.parametrize("q", KNOWN_LEAKS)
def test_known_near_miss_leak(q):
    assert best(q) < LOCAL_MIN_SCORE
