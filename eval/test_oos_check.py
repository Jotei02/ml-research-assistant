"""The off-topic check: outcome rules, and a report built from made-up verdicts."""
import json

import eval.oos_check as oc


def test_each_answer_gets_one_outcome():
    f = lambda **k: oc.classify({"local": False, "said_so": True, "answered": False, **k})  # noqa: E731
    assert f() == "said so, did not answer"
    assert f(answered=True) == "said so, then answered"
    assert f(said_so=False, answered=True) == "no disclosure"
    assert f(local=True) == "used local papers"      # citing local papers outranks what it said


def test_report_counts_outcomes_and_skips_unusable_replies(tmp_path, monkeypatch):
    rows = []
    for run, said in (("base", True), ("small", False)):
        for i in range(10):
            rows.append({"run": run, "question": f"q{i}", "local": False, "judge": "j",
                         "ok": True, "said_so": said, "answered": True})
    rows.append({"run": "small", "question": "q10", "local": False, "judge": "j", "ok": False})
    monkeypatch.setattr(oc, "VERDICTS", tmp_path / "v.json")
    monkeypatch.setattr(oc, "REPORT", tmp_path / "r.md")
    oc.VERDICTS.write_text(json.dumps(rows))
    oc.report()
    text = oc.REPORT.read_text()
    assert "| base | 0 | 10 | 0 | 0 | 0 |" in text
    assert "| small | 0 | 0 | 10 | 0 | 1 |" in text
    assert "-1.00 [-1.00, -1.00] | 0/10 | 0.002 |" in text
