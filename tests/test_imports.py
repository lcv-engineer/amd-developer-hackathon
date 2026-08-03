"""
Import smoke tests.

Every page is wired into app.py by module path, so a renamed or missing file
only surfaces when a user clicks the nav item. These tests catch it in CI.
"""

import importlib

import pytest

# One entry per branch of the nav dispatch in app.py.
PAGE_MODULES = [
    "agents.apar.page",
    "agents.assistant.page",
    "agents.contract.page",
    "agents.dashboard.page",
    "agents.email.page",
    "agents.invoice.page",
    "agents.jd.page",
    "agents.meeting.page",
    "agents.social.page",
    "agents.support.page",
]


def test_app_imports():
    """app.py imports every page at module level — this exercises all of them."""
    importlib.import_module("app")


@pytest.mark.parametrize("module", PAGE_MODULES)
def test_page_module_imports(module):
    importlib.import_module(module)


@pytest.mark.parametrize("module", ["core.ai", "core.parsing", "routing.intent", "routing.actions"])
def test_core_module_imports(module):
    importlib.import_module(module)
