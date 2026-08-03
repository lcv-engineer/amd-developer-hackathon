"""
End-to-end smoke tests for every agent, with the model call stubbed out.

These run the real step wiring — prompt assembly, result chaining, parsing —
without touching a network or an API key. They are what catches a step reading
the wrong `prev` index after a refactor.
"""

import pytest

import agents.contract.agent as contract
import agents.email.agent as email
import agents.invoice.agent as invoice
import agents.invoice.parser as invoice_parser
import agents.jd.agent as jd
import agents.meeting.agent as meeting
import agents.social.agent as social
import agents.support.agent as support


ONE_LINER = "TYPE=request; URGENCY=high; SUMMARY=customer wants a refund today"

# Superset of every object shape the agents ask for — each reads only its keys.
JSON_OBJECT = (
    '{"linkedin": "post", "x": "tweet", "newsletter": "Subject: hi",'
    ' "responsibilities": ["ship"], "requirements": ["python"],'
    ' "nice_to_have": [], "perks_hint": "small team"}'
)
JSON_ARRAY = '[{"action": "follow up", "owner": "Vi", "deadline": "Friday",' \
             ' "clause": "Termination", "risk": "high", "detail": "d", "suggestion": "s"}]'


def fake_ask(prompt, system=""):
    """Answer in whatever shape the system prompt demands."""
    if "JSON array" in system:
        return JSON_ARRAY
    if "JSON" in system:
        return JSON_OBJECT
    if "ONE line" in system or "ONE short line" in system:
        return ONE_LINER
    return "Generated prose body."


@pytest.fixture
def stub_ai(monkeypatch):
    """Patch ask_ai in every module that imported it by name."""
    for module in (email, invoice_parser, meeting, contract, social, jd, support):
        monkeypatch.setattr(module, "ask_ai", fake_ask)


pytestmark = pytest.mark.usefixtures("stub_ai", "no_render")


def test_email_agent_returns_the_reply(slot):
    reply = email.run_email_agent(
        "Where is my order?", "Formal", "Vi", "Alex", "shipping delay", "Support Lead", slot
    )
    assert reply == "Generated prose body."


def test_invoice_agent_returns_validated_rows(slot):
    rows = invoice.run_invoice_agent("2 hours of design at 50", "USD", slot)
    assert rows == []  # fake_ask returns no array for the parser's system prompt


def test_invoice_agent_validates_and_totals(slot, monkeypatch):
    monkeypatch.setattr(
        invoice, "parse_items_from_text",
        lambda text, currency: [{"description": "Design", "qty": 2, "rate": 50}],
    )
    rows = invoice.run_invoice_agent("anything", "USD", slot)
    assert rows == [{"description": "Design", "qty": 2.0, "rate": 50.0, "total": 100.0}]


def test_meeting_agent_shape(slot):
    result = meeting.run_meeting_agent("Vi and Alex met about Q3.", slot)
    assert set(result) == {"meta", "actions", "summary"}
    assert result["meta"] == ONE_LINER
    assert result["actions"][0]["owner"] == "Vi"
    assert result["summary"] == "Generated prose body."


def test_contract_agent_shape(slot):
    result = contract.run_contract_agent("This agreement...", slot)
    assert set(result) == {"meta", "risks", "summary"}
    assert result["risks"][0]["risk"] == "high"


def test_social_agent_returns_polished_posts(slot):
    result = social.run_social_agent("our launch", "drive signups", slot)
    assert set(result) == {"meta", "posts"}
    assert result["posts"]["linkedin"] == "post"


def test_jd_agent_shape(slot):
    result = jd.run_jd_agent("Backend Engineer", "Platform", "remote", slot)
    assert set(result) == {"meta", "structure", "jd"}
    assert result["structure"]["responsibilities"] == ["ship"]
    assert result["jd"] == "Generated prose body."


def test_support_agent_shape(slot):
    result = support.run_support_agent("I was double charged", "OpsCopilot", slot)
    assert set(result) == {"classification", "plan", "reply"}
    assert result["classification"] == ONE_LINER
    assert result["reply"] == "Generated prose body."


def test_agents_survive_an_empty_model_response(slot, monkeypatch):
    """first_line() used to be splitlines()[0], which raised IndexError on ''."""
    for module in (meeting, contract, support, jd, social, email):
        monkeypatch.setattr(module, "ask_ai", lambda prompt, system="": "")
    assert meeting.run_meeting_agent("notes", slot)["meta"] == ""
    assert support.run_support_agent("ticket", "prod", slot)["classification"] == ""
