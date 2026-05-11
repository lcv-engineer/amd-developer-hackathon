import json
import re
from core.ai import ask_ai
from routing.system_prompt import ROUTING_SYSTEM_PROMPT


# Maps tone hints Claude might return → our exact selectbox option strings
TONE_MAP = {
    "formal": "Formal", "friendly": "Friendly",
    "concise": "Concise", "empathetic": "Empathetic",
}


def route_request(user_input: str) -> dict:
    """
    Classify the user's free-text request and extract structured data.

    Asks Claude for a single JSON object — no prose, no markdown.
    Then validates and normalises every field before returning.

    Return shapes:
      email   → {intent, confidence, original_email, tone_hint, tone_reason, context}
      invoice → {intent, confidence, client_name, items[{description,qty,rate}], notes}
      general → {intent, confidence, response}
    """
    raw = ask_ai(user_input, system=ROUTING_SYSTEM_PROMPT)

    # ── Extract JSON robustly ──────────────────────────────────────────────
    # Use regex to find the first {...} block — handles preamble/postamble/
    # code fences that Claude sometimes adds despite instructions.
    match = re.search(r'\{[\s\S]*?\}(?=\s*$|\s*```)', raw)  # prefer last {...} before end
    if not match:
        match = re.search(r'\{[\s\S]*\}', raw)              # fallback: first {...} anywhere
    clean = match.group(0) if match else raw.strip()

    try:
        data = json.loads(clean)
    except json.JSONDecodeError:
        return {"intent": "general", "confidence": "low", "response": raw.strip()}

    # ── Validate and normalise per intent ────────────────────────────────
    intent     = str(data.get("intent", "general")).lower().strip()
    confidence = str(data.get("confidence", "medium")).lower().strip()
    if confidence not in ("high", "medium", "low"):
        confidence = "medium"

    if intent == "email":
        raw_tone = str(data.get("tone_hint", "")).lower().strip()
        return {
            "intent":         "email",
            "confidence":     confidence,
            "original_email": str(data.get("original_email", "")).strip(),
            "tone_hint":      TONE_MAP.get(raw_tone, "Formal"),
            "tone_reason":    str(data.get("tone_reason", "")).strip(),
            "context":        str(data.get("context", "")).strip(),
        }

    if intent == "invoice":
        # Sanitise items — each must have description, qty ≥ 1, rate ≥ 0
        raw_items = data.get("items", [])
        clean_items = []
        for item in (raw_items if isinstance(raw_items, list) else []):
            if not isinstance(item, dict):
                continue
            desc = str(item.get("description", "")).strip()
            if not desc:
                continue
            try:
                qty  = max(1, int(float(item.get("qty",  1) or 1)))
                rate = max(0.0, float(item.get("rate", 0) or 0))
            except (TypeError, ValueError):
                qty, rate = 1, 0.0
            clean_items.append({"description": desc, "qty": qty, "rate": rate})

        return {
            "intent":      "invoice",
            "confidence":  confidence,
            "client_name": str(data.get("client_name", "")).strip(),
            "items":       clean_items,
            "notes":       str(data.get("notes", "")).strip(),
        }

    if intent == "meeting":
        return {
            "intent":        "meeting",
            "confidence":    confidence,
            "notes_snippet": str(data.get("notes_snippet", "")).strip(),
        }

    # Default: general
    return {
        "intent":     "general",
        "confidence": confidence,
        "response":   str(data.get("response", "")).strip(),
    }