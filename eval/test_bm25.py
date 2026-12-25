# eval/test_bm25.py
from retrieval.bm25 import BM25, rrf, tokenize


def test_tokenize_keeps_decimals_and_hyphens():
    assert tokenize("The R-peak F1 was 0.97 in PPG-only") == ["r-peak", "f1", "0.97", "ppg-only"]


def test_bm25_ranks_exact_term_first():
    docs = ["pulse transit time and blood pressure", "heart rate from ballistocardiogram",
            "ballistocardiogram J-peak detection with transformers"]
    bm = BM25(docs)
    assert bm.top("J-peak ballistocardiogram", 3)[0] == 2
    assert bm.top("nothing matches here", 3) == []


def test_rrf_rewards_agreement():
    assert rrf([["a", "b", "c"], ["b", "a", "d"]])[:2] in (["a", "b"], ["b", "a"])
    assert rrf([["a", "b"], ["c", "b"]])[0] == "b"
