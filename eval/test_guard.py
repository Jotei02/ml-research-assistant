# eval/test_guard.py
"""Numeric guard modes, with search and the LLM mocked (no Ollama, no index)."""
import agent.agent as ag


class _Tool:
    def __init__(self, text):
        self.text = text

    def invoke(self, _):
        return self.text


def _setup(monkeypatch, mode, answer):
    monkeypatch.setattr(ag, "GUARD_MODE", mode)
    monkeypatch.setattr(ag, "NUMERIC_GUARD", mode != "off")
    monkeypatch.setattr(ag, "search_local_papers", _Tool("[1] Paper (arXiv:2401.00001) — Results\nMAE was 4.2 mmHg."))
    calls = []

    def fake_run(agent_input, history=None):
        calls.append(agent_input)
        text = answer if len(calls) == 1 else "MAE was 4.2 mmHg [1]."
        return {"answer": text, "tools_used": [], "sources": [], "context": ""}
    monkeypatch.setattr(ag, "_run", fake_run)
    return calls


def test_note_mode_keeps_answer_and_adds_note(monkeypatch):
    calls = _setup(monkeypatch, "note", "MAE was 4.2 mmHg and SD 7.9 [1].")
    out = ag.ask("What MAE did the BP study report?")
    assert out["answer"].startswith("MAE was 4.2 mmHg and SD 7.9 [1].")
    assert "could not be verified" in out["answer"] and "7.9" in out["answer"]
    assert len(calls) == 1                      # no second LLM call
    assert "guard_rewrite" not in out["timings"]


def test_note_mode_silent_when_all_numbers_grounded(monkeypatch):
    _setup(monkeypatch, "note", "MAE was 4.2 mmHg [1].")
    assert "could not be verified" not in ag.ask("What MAE?")["answer"]


def test_rewrite_mode_still_available(monkeypatch):
    calls = _setup(monkeypatch, "rewrite", "MAE was 4.2 mmHg and SD 7.9 [1].")
    out = ag.ask("What MAE did the BP study report?")
    assert len(calls) == 2 and out["answer"] == "MAE was 4.2 mmHg [1]."


def test_off_mode_does_nothing(monkeypatch):
    _setup(monkeypatch, "off", "MAE was 4.2 mmHg and SD 7.9 [1].")
    assert "could not be verified" not in ag.ask("What MAE?")["answer"]


def test_numbers_split_by_the_pdf_parser_count_as_grounded():
    ctx = "F1 (** 0 _._ 786 _±_ 0 _._ 105 **), count error 2.790_±_1.356|**0.862**|_±_**.584**"
    assert ag._ungrounded_numbers("F1 0.786 ± 0.105, error 2.790 ± 1.356, best **0.862**", ctx) == []
    assert ag._ungrounded_numbers("F1 0.787", ctx) == ["0.787"]
    assert ag._ungrounded_numbers("it was 2019.", "in 2019. 45 people") == []
