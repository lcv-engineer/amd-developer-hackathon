"""Shared driver for the multi-step agents and their live trace panel."""

import time
from dataclasses import dataclass
from typing import Callable, Optional

from core.components.agent_steps import render_agent_steps


@dataclass
class Step:
    """
    One step of an agent trace.

    title   — short step name shown in the panel
    running — detail line shown while this step is the active one
    run     — callable(prev) -> result, where `prev` holds earlier step results
    done    — callable(result) -> the detail line shown once the step finishes
    """

    title: str
    running: str
    run: Callable
    done: Optional[Callable] = None


def run_steps(step_slot, panel_title: str, steps: list) -> list:
    """
    Run `steps` in order, repainting the trace panel after each one.

    Every agent used to hand-roll this: build the state dicts, render, time the
    call, mark the step done, promote the next one, render again. Returns the
    list of step results so each agent can assemble its own return shape.
    """
    state = [
        {
            "title": s.title,
            "detail": s.running if i == 0 else f"Waiting on Step {i}…",
            "status": "active" if i == 0 else "pending",
        }
        for i, s in enumerate(steps)
    ]

    def paint():
        with step_slot.container():
            render_agent_steps(state, title=panel_title)

    paint()

    results = []
    for i, step in enumerate(steps):
        started = time.perf_counter()
        result = step.run(results)
        results.append(result)

        state[i].update(
            status="done",
            seconds=time.perf_counter() - started,
            detail=step.done(result) if step.done else "Done.",
        )
        if i + 1 < len(steps):
            state[i + 1]["status"] = "active"
            state[i + 1]["detail"] = steps[i + 1].running
        paint()

    return results
