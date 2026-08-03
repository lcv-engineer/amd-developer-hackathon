"""Tests for core.agent_runner — the shared multi-step agent driver."""

import pytest

import core.agent_runner as runner
from core.agent_runner import Step, run_steps


@pytest.fixture
def painted(monkeypatch):
    """Capture a deep-enough copy of the panel state on every repaint."""
    frames = []

    def fake_render(state, title=""):
        frames.append(([dict(s) for s in state], title))

    monkeypatch.setattr(runner, "render_agent_steps", fake_render)
    return frames


def _steps():
    return [
        Step("First", "running one", lambda prev: "a", lambda r: f"got {r}"),
        Step("Second", "running two", lambda prev: prev[0] + "b", lambda r: f"got {r}"),
    ]


def test_returns_every_step_result(painted, slot):
    assert run_steps(slot, "panel", _steps()) == ["a", "ab"]


def test_later_steps_see_earlier_results(painted, slot):
    """prev is how a step reads what came before — the whole point of chaining."""
    seen = []
    steps = [
        Step("First", "…", lambda prev: "x", lambda r: ""),
        Step("Second", "…", lambda prev: seen.append(list(prev)) or "y", lambda r: ""),
    ]
    run_steps(slot, "panel", steps)
    assert seen == [["x"]]


def test_repaints_once_up_front_then_once_per_step(painted, slot):
    run_steps(slot, "panel", _steps())
    assert len(painted) == 3


def test_initial_frame_marks_first_step_active(painted, slot):
    run_steps(slot, "panel", _steps())
    state, title = painted[0]
    assert title == "panel"
    assert state[0]["status"] == "active"
    assert state[0]["detail"] == "running one"
    assert state[1]["status"] == "pending"
    assert state[1]["detail"] == "Waiting on Step 1…"


def test_finished_step_gets_done_detail_and_timing(painted, slot):
    run_steps(slot, "panel", _steps())
    state, _ = painted[1]
    assert state[0]["status"] == "done"
    assert state[0]["detail"] == "got a"
    assert isinstance(state[0]["seconds"], float)


def test_next_step_is_promoted_to_active(painted, slot):
    run_steps(slot, "panel", _steps())
    state, _ = painted[1]
    assert state[1]["status"] == "active"
    assert state[1]["detail"] == "running two"


def test_final_frame_has_everything_done(painted, slot):
    run_steps(slot, "panel", _steps())
    state, _ = painted[-1]
    assert [s["status"] for s in state] == ["done", "done"]


def test_step_without_done_callback_falls_back(painted, slot):
    run_steps(slot, "panel", [Step("Only", "…", lambda prev: 1)])
    assert painted[-1][0][0]["detail"] == "Done."
