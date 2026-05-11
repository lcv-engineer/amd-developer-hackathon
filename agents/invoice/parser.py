import json
import re
from core.ai import ask_ai


def parse_items_from_text(text: str, currency: str) -> list[dict]:
    """
    Ask Claude to extract line items from a plain-English description.
    Returns [{description, qty, rate, total}] ready to drop into the form.
    """
    system = """You are a billing assistant. Extract invoice line items from the user's description.
Output ONLY a valid JSON array — no explanation, no markdown, no code fences.

Rules:
- Each element: {"description": "<clean name>", "qty": <number>, "rate": <number>}
- qty  = number of units (hours, items, etc.) — default 1 if not stated
- rate = price per unit — default 0 if not stated
- Strip currency symbols from rate (store the number only)
- Round qty and rate to 2 decimal places
- If the user gives a flat fee with no quantity, use qty=1 and rate=flat fee amount
- Produce one item per distinct service/product mentioned
- Do NOT add items that were not mentioned"""

    raw = ask_ai(f"Currency hint: {currency}\n\n{text}", system=system)

    match = re.search(r'\[[\s\S]*\]', raw)
    if not match:
        return []

    try:
        raw_items = json.loads(match.group(0))
    except json.JSONDecodeError:
        return []

    clean = []
    for item in raw_items if isinstance(raw_items, list) else []:
        if not isinstance(item, dict):
            continue
        desc = str(item.get("description", "")).strip()
        if not desc:
            continue
        try:
            qty  = round(max(0.01, float(item.get("qty",  1) or 1)), 2)
            rate = round(max(0.0,  float(item.get("rate", 0) or 0)), 2)
        except (TypeError, ValueError):
            qty, rate = 1.0, 0.0
        clean.append({"description": desc, "qty": qty, "rate": rate, "total": round(qty * rate, 2)})

    return clean