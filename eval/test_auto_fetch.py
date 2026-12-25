# eval/test_auto_fetch.py
"""Auto-fetch with arXiv and ingestion mocked: no network, no index changes."""
from types import SimpleNamespace

import agent.tools as t


def _res(title, pid):
    return SimpleNamespace(title=title, entry_id=f"http://arxiv.org/abs/{pid}v1")


def test_adds_top_paper_when_score_clears(monkeypatch):
    monkeypatch.setattr(t, "AUTO_FETCH", True)
    monkeypatch.setattr(t, "run_arxiv_search", lambda q: ([(8.1, _res("Good", "2401.00001"))], 8.1))
    calls = []
    monkeypatch.setattr(t, "ingest_paper", lambda u: calls.append(u) or
                        {"paper_id": "2401.00001", "chunks_added": 12, "title": "Good", "status": "new"})
    assert t.auto_fetch("q") == {"paper_id": "2401.00001", "title": "Good", "score": 8.1}
    assert calls == ["http://arxiv.org/abs/2401.00001v1"]


def test_declines_below_threshold(monkeypatch):
    monkeypatch.setattr(t, "AUTO_FETCH", True)
    monkeypatch.setattr(t, "run_arxiv_search", lambda q: ([(1.0, _res("Weak", "2401.00002"))], 1.0))
    monkeypatch.setattr(t, "ingest_paper", lambda u: (_ for _ in ()).throw(AssertionError("ingested")))
    assert t.auto_fetch("q") is None


def test_off_does_nothing(monkeypatch):
    monkeypatch.setattr(t, "AUTO_FETCH", False)
    monkeypatch.setattr(t, "run_arxiv_search", lambda q: (_ for _ in ()).throw(AssertionError("searched")))
    assert t.auto_fetch("q") is None


def test_network_error_is_swallowed(monkeypatch):
    monkeypatch.setattr(t, "AUTO_FETCH", True)
    monkeypatch.setattr(t, "run_arxiv_search", lambda q: (_ for _ in ()).throw(OSError("offline")))
    assert t.auto_fetch("q") is None


def test_evals_force_auto_fetch_off():
    from pathlib import Path
    root = Path(__file__).resolve().parent
    for f in ("answer_eval.py", "followup_eval.py"):
        assert 'os.environ["AUTO_FETCH"] = "0"' in (root / f).read_text(), f
