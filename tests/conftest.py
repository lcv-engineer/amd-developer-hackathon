"""Shared fixtures — a stand-in for the Streamlit placeholder each agent paints into."""

from contextlib import contextmanager

import pytest

import core.agent_runner as runner


class FakeSlot:
    """Stands in for a Streamlit placeholder; `.container()` is a no-op scope."""

    @contextmanager
    def container(self):
        yield


@pytest.fixture
def slot():
    return FakeSlot()


@pytest.fixture
def no_render(monkeypatch):
    """Swallow the trace panel so agent tests need no Streamlit runtime."""
    monkeypatch.setattr(runner, "render_agent_steps", lambda state, title="": None)
