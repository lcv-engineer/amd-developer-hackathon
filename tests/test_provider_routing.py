"""
Tests for the sidebar provider toggle.

The open-source (Mistral / AMD) path is the default and the whole point of the
submission — a regression here silently sends every request to OpenAI.
"""

from types import SimpleNamespace

import pytest

import core.ai as ai
from core.providers.hf import PROVIDERS


@pytest.fixture
def stub_providers(monkeypatch):
    """Replace both provider calls with markers so we can see which one ran."""
    monkeypatch.setattr(ai, "ask_hf", lambda prompt, system="": "hf")
    monkeypatch.setattr(ai, "ask_openai", lambda prompt, system="": "openai")

    def set_session(**state):
        monkeypatch.setattr(ai, "st", SimpleNamespace(session_state=state))

    return set_session


def test_open_source_selection_routes_to_hf(stub_providers):
    stub_providers(provider=PROVIDERS[0])
    assert ai.ask_ai("hello") == "hf"


def test_openai_selection_routes_to_openai(stub_providers):
    stub_providers(provider=PROVIDERS[1])
    assert ai.ask_ai("hello") == "openai"


def test_defaults_to_open_source_when_unset(stub_providers):
    """Before the sidebar renders there is no `provider` key in session state."""
    stub_providers()
    assert ai.ask_ai("hello") == "hf"


def test_providers_are_distinct_and_open_source_is_first():
    assert PROVIDERS[0] != PROVIDERS[1]
    assert "Open-source" in PROVIDERS[0]
