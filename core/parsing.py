"""Shared helpers for pulling structured data out of model responses."""

import json
import re


# Outermost {...} / [...] block. Greedy on purpose so nested objects and
# arrays-of-objects survive intact.
_PATTERNS = {dict: r"\{[\s\S]*\}", list: r"\[[\s\S]*\]"}


def extract_json(raw: str, default=None):
    """
    Pull the first JSON object or array out of a model response.

    Models add preamble, trailing commentary, or ``` fences despite being told
    not to, so we locate the JSON block rather than parsing the whole string.
    The shape to look for comes from `default` — pass {} for an object, [] for
    an array. Anything unparseable, or parseable but of the wrong shape,
    returns an empty value of that same type.
    """
    if default is None:
        default = {}
    pattern = _PATTERNS.get(type(default))
    if pattern is None:
        raise TypeError("default must be a dict or a list")
    empty = type(default)()

    match = re.search(pattern, raw or "")
    if not match:
        return empty

    try:
        parsed = json.loads(match.group(0))
    except json.JSONDecodeError:
        return empty

    return parsed if isinstance(parsed, type(default)) else empty


def first_line(text: str, limit: int) -> str:
    """
    First non-empty line of a response, truncated to `limit` characters.

    Several agents ask for a single KEY=value line and then read line one.
    Indexing straight into splitlines() raises IndexError when the model
    returns nothing at all, which is exactly when we least want a crash.
    """
    lines = (text or "").strip().splitlines()
    return lines[0].strip()[:limit] if lines else ""
