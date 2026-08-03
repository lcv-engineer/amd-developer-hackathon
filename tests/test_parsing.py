"""Tests for core.parsing.extract_json — the shared LLM-output JSON reader."""

import pytest

from core.parsing import extract_json, first_line


def test_plain_object():
    assert extract_json('{"a": 1}', {}) == {"a": 1}


def test_plain_array():
    assert extract_json('[{"a": 1}]', []) == [{"a": 1}]


def test_strips_preamble_and_code_fence():
    raw = 'Sure! Here you go:\n```json\n{"intent": "email"}\n```\nHope that helps.'
    assert extract_json(raw, {}) == {"intent": "email"}


def test_keeps_nested_objects_intact():
    """A non-greedy match would truncate at the first closing brace."""
    raw = '{"client": "Acme", "items": [{"qty": 2, "meta": {"x": 1}}]}'
    assert extract_json(raw, {})["items"] == [{"qty": 2, "meta": {"x": 1}}]


def test_unparseable_returns_empty_of_requested_type():
    assert extract_json("no json here at all", {}) == {}
    assert extract_json("no json here at all", []) == []


def test_malformed_json_returns_empty():
    assert extract_json('{"a": 1,,,}', {}) == {}


def test_wrong_shape_returns_empty():
    """Asking for an object but getting an array is a miss, not a crash."""
    assert extract_json('[1, 2, 3]', {}) == {}


def test_empty_and_none_input():
    assert extract_json("", {}) == {}
    assert extract_json(None, {}) == {}


def test_default_is_object():
    assert extract_json('{"a": 1}') == {"a": 1}


def test_returns_a_fresh_container_each_call():
    first = extract_json("nope", [])
    first.append("mutated")
    assert extract_json("nope", []) == []


def test_rejects_unsupported_default():
    with pytest.raises(TypeError):
        extract_json('{"a": 1}', "string default")


def test_first_line_takes_line_one_and_truncates():
    assert first_line("TYPE=request; URGENCY=high\nignored", 12) == "TYPE=request"


def test_first_line_strips_surrounding_whitespace():
    assert first_line("\n\n  hello  \nworld", 80) == "hello"


def test_first_line_survives_empty_response():
    """Indexing splitlines()[0] used to raise IndexError here."""
    assert first_line("", 80) == ""
    assert first_line("   \n  ", 80) == ""
    assert first_line(None, 80) == ""
