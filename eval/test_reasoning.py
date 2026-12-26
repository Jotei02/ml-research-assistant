"""Thinking text must not reach the user (qwen3:4b sends it even with thinking off)."""
from types import SimpleNamespace

import agent.agent as ag


def test_reasoning_is_removed_and_normal_answers_are_untouched():
    assert ag.strip_reasoning("Okay, the user asks...\n</think>\n\nMAE was 4.2 [1].") == "MAE was 4.2 [1]."
    assert ag.strip_reasoning("<think>a</think> b </think> Final.") == "Final."
    assert ag.strip_reasoning("MAE was 4.2 [1].\n") == "MAE was 4.2 [1].\n"


def test_run_returns_only_the_answer(monkeypatch):
    fake = SimpleNamespace(invoke=lambda _: {"output": "Okay...</think>Yes [1].", "intermediate_steps": []})
    monkeypatch.setattr(ag, "_get_executor", lambda: fake)
    assert ag._run("q")["answer"] == "Yes [1]."


def test_follow_up_rewrite_survives_long_reasoning(monkeypatch):
    llm = SimpleNamespace(invoke=lambda _: SimpleNamespace(content="Hmm. " * 200 + "</think>diastolic error of BP-Net"))
    monkeypatch.setattr(ag, "_build_llm", lambda: llm)
    assert ag._condense("and diastolic?", [("systolic error of BP-Net?", "5 mmHg")]) == "diastolic error of BP-Net"
