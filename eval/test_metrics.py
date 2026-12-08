# eval/test_metrics.py  -- model-free tests: python -m pytest eval/test_metrics.py
from eval.metrics import is_relevant, first_relevant_rank, summarize_ranks, gate_sweep, frange
from eval.retrieval_eval import evaluate


def test_relevance_ignores_whitespace_and_quotes():
    assert is_relevant("the model’s  fit", "x\nthe model's fit y")
    assert not is_relevant("absent sentence here", "something else")


def test_ranks_and_summary():
    assert first_relevant_rank("needle in", ["a", "b needle in c"]) == 2
    s = summarize_ranks([1, 2, None, 6], k=5)
    assert s["hit@5"] == 0.5 and abs(s["mrr@5"] - (1 + 0.5) / 4) < 1e-9


def test_gate_sweep():
    rows = gate_sweep([5, 3, -1], [-2, 0.5], [0])
    r = rows[0]
    assert (r["tp"], r["fn"], r["fp"], r["tn"]) == (2, 1, 1, 1)
    assert abs(r["precision"] - 2 / 3) < 1e-9 and abs(r["recall"] - 2 / 3) < 1e-9


def test_frange():
    assert frange(-1, 1, 0.5) == [-1, -0.5, 0, 0.5, 1]


def test_evaluate_with_fake_retrievers():
    gold = [{"id": "q1", "question": "q", "evidence": "gold sentence here", "type": "factual",
             "paper_id": "p", "section": "S"}]
    sem = lambda q, n: ["x"] * 6 + ["has gold sentence here"]          # right chunk at rank 7
    rer = lambda q, k: [("has gold sentence here", "S")]                 # reranker rescues it
    r = evaluate(gold, sem, rer)
    assert r["semantic"]["hit@5"] == 0 and r["reranked"]["hit@5"] == 1 and r["semantic@15"]["hit@15"] == 1


def test_multi_evidence_any_quote_counts():
    assert is_relevant(["quote from paper A", "quote from paper B"], "xx quote from paper B yy")
    assert not is_relevant(["quote from paper A"], "unrelated")
