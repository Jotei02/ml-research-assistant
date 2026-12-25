# eval/test_pipeline_units.py  -- no models needed: python -m pytest eval/test_pipeline_units.py
"""Unit tests for the measurement plumbing: per-stage timings and the two-pass answer eval."""
import time

from timing import collect, stage
import eval.answer_eval as ae


def test_stage_is_noop_outside_collect():
    with stage("x"):
        pass                                   # must not raise or leak state


def test_stages_sum_repeats_and_nest():
    with collect() as t:
        for _ in range(2):
            with stage("a"):
                time.sleep(0.01)
        with stage("outer"):
            with stage("inner"):
                time.sleep(0.01)
    assert set(t) == {"a", "outer", "inner"}
    assert t["a"] >= 0.02                      # repeated calls add up
    assert t["outer"] >= t["inner"] > 0        # nested stages are both recorded


def test_collect_records_are_independent():
    with collect() as t1:
        with stage("a"):
            pass
    with collect() as t2:
        pass
    assert "a" in t1 and t2 == {}


def test_judge_one_in_corpus(monkeypatch):
    seen = {}
    def fake_judge(prompt, model=None):
        seen["model"] = model
        return {"correct": 1, "why": "matches"}
    monkeypatch.setattr(ae, "judge", fake_judge)
    rec = {"kind": "in", "question": "q", "answer": "a", "gold_answer": "g", "routed_local": True}
    out = ae.judge_one(rec, "judge-x")
    assert out["correct"] == 1 and out["why"] == "matches" and seen["model"] == "judge-x"


def test_judge_one_oos_declined_needs_no_local_sources(monkeypatch):
    monkeypatch.setattr(ae, "judge", lambda p, model=None: {"declined": 1, "why": ""})
    routed = ae.judge_one({"kind": "oos", "question": "q", "answer": "a", "routed_local": True})
    clean = ae.judge_one({"kind": "oos", "question": "q", "answer": "a", "routed_local": False})
    assert routed["declined"] == 0             # cited local papers: not a decline, whatever the judge says
    assert clean["declined"] == 1


def test_judge_failure_counts_as_wrong(monkeypatch):
    monkeypatch.setattr(ae, "judge", lambda p, model=None: {})   # unparseable judge output
    rec = ae.judge_one({"kind": "in", "question": "q", "answer": "a", "gold_answer": "g",
                        "routed_local": True})
    assert rec["correct"] == 0 and rec["judge_error"] == 1
