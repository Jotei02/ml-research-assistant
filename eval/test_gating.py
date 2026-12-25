# eval/test_gating.py  -- needs the index + Ollama: python -m pytest eval/test_gating.py
"""Routing gate with the default config (hybrid search, bge-reranker-v2-m3, gate 0.6322).
Out-of-corpus scores in comments: 50 papers, eval/results/E_routing_t50_routing.md."""
import pytest

from retrieval.retriever import retrieve, LOCAL_MIN_SCORE

SHOULD_PASS = [
    "difference between PAT and PTT",
    "BCG heartbeat detection with deep learning",
    "which PPG fiducial point was used for pulse arrival time",
    "how is the ECG R-peak detected",
]
SHOULD_BLOCK = [
    "what is the capital of France",                  # 0.00 unrelated
    "how many planets are in our solar system?",      # 0.03 unrelated
    "how does surface EMG measure muscle fatigue",    # 0.01 near miss
    "how is body temperature estimated from wearable sensors",   # 0.41 near miss
]
# Known limitation: topical near misses score like in-corpus questions (similarity is not answerability).
KNOWN_LEAKS = [
    "how is blood glucose estimated non-invasively from PPG",   # 0.98
    "EEG seizure detection with deep learning",                 # 0.80 (the cosine gate blocked this one)
]


def best(q):
    r = retrieve(q, min_score=None)
    return r[0].rerank_score if r else float("-inf")


@pytest.mark.parametrize("q", SHOULD_PASS)
def test_in_corpus_passes(q):
    assert best(q) >= LOCAL_MIN_SCORE


@pytest.mark.parametrize("q", SHOULD_BLOCK)
def test_out_of_corpus_blocked(q):
    assert best(q) < LOCAL_MIN_SCORE


@pytest.mark.xfail(reason="near miss: topically similar but unanswerable; see docs/design.md, gate", strict=True)
@pytest.mark.parametrize("q", KNOWN_LEAKS)
def test_known_near_miss_leak(q):
    assert best(q) < LOCAL_MIN_SCORE
