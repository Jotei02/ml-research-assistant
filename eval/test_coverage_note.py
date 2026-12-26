# eval/test_coverage_note.py
"""The "my papers don't cover this" sentence, with search and the LLM mocked."""
import pytest

import agent.agent as ag

NOTHING = "No relevant local results for this."
FOUND = "[1] Paper (arXiv:2401.00001) — Results\nMAE was 4.2 mmHg."
SOURCE = {"paper_id": "2401.00001", "title": "Paper", "section": "Results"}


class _Search:
    def __init__(self, *texts):
        self.texts = list(texts)

    def invoke(self, _):
        return self.texts.pop(0) if len(self.texts) > 1 else self.texts[0]


@pytest.fixture
def run(monkeypatch):
    def go(*searches, added=None, answer="Paris.", sources=(), stopped=False, question="What is the capital of France?"):
        monkeypatch.setattr(ag, "search_local_papers", _Search(*searches))
        monkeypatch.setattr(ag, "auto_fetch", lambda q: added)
        monkeypatch.setattr(ag, "_run", lambda *a, **k: {
            "answer": answer, "tools_used": [], "sources": list(sources), "context": "", **({"stopped": True} if stopped else {})})
        return ag.ask(question)["answer"]
    return go


def test_said_first_when_no_paper_covers_it(run):
    answer = run(NOTHING)
    assert answer.startswith(ag.NOT_COVERED) and answer.endswith("Paris.")


def test_silent_when_the_papers_cover_it(run):
    assert run(FOUND, answer="4.2 mmHg [1].") == "4.2 mmHg [1]."


def test_names_the_paper_it_added(run):
    answer = run(NOTHING, FOUND, added={"title": "New paper", "paper_id": "2401.00001"})
    assert "didn't cover" in answer and "New paper (2401.00001)" in answer and ag.NOT_COVERED not in answer


def test_added_paper_that_does_not_help_is_not_credited(run):
    assert run(NOTHING, NOTHING, added={"title": "New paper", "paper_id": "2401.00001"}).startswith(ag.NOT_COVERED)


def test_silent_when_the_model_found_a_local_paper_with_its_own_search(run):
    assert run(NOTHING, sources=[SOURCE], answer="See [1].") == "See [1]."


def test_small_talk_and_unfinished_answers_get_no_note(run):
    assert run(NOTHING, question="hello", answer="Hi!") == "Hi!"
    assert run(NOTHING, stopped=True, answer="I could not finish.") == "I could not finish."
