import streamlit as st
from routing.intent import TONE_MAP


# Maps tone hints Claude might return → our exact selectbox option strings
# (re-exported from intent for backward compatibility)
_ = TONE_MAP  # imported to confirm it exists

# Chip labels → the text that gets injected into the input when clicked
QUICK_CHIPS = {
    "✉️  Reply to email":     "I need to reply to an email. Here is the email I received:\n\n",
    "🧾  Create invoice":     "I need to create an invoice for a client.",
    "📝  Meeting notes":      "Please summarise my meeting notes:\n\n",
    "📄  Review contract":    "Please review this contract:\n\n",
    "📣  Social posts":       "Write social media posts about: ",
    "💬  Ask a question":     "I have a business question: ",
}


def _routing_message(result: dict) -> tuple[str, str]:
    """
    Return (tool_label, conversational_message) for a routing confirmation.
    Called only for email / invoice intents.
    """
    intent = result.get("intent")

    if intent == "email":
        tone   = result.get("tone_hint", "Formal")
        reason = result.get("tone_reason", "")
        reason_part = f" — {reason}" if reason else ""
        email_snippet = result.get("original_email", "")
        snippet_part  = " I've copied your email text into the form." if email_snippet else ""
        msg = (
            f"Got it! I can see you need to draft an email reply. "
            f"I've selected a **{tone}** tone{reason_part}.{snippet_part} "
            f"Open the Email Assistant below to review and generate your reply."
        )
        return "Open Email Assistant →", msg

    if intent == "invoice":
        client = result.get("client_name", "")
        items  = result.get("items", [])
        client_part = f" for **{client}**" if client else ""
        items_part  = f" with **{len(items)} line item(s)** already filled in" if items else ""
        msg = (
            f"Sure thing! I'll open the Invoice Generator{client_part}{items_part}. "
            f"Just confirm the details and click Preview."
        )
        return "Open Invoice Generator →", msg

    if intent == "meeting":
        snippet = result.get("notes_snippet", "")
        snippet_part = " I've copied your notes into the form." if snippet else ""
        msg = (
            f"Got it! I'll open the Meeting Notes tool so I can parse, extract action items, "
            f"and format a summary.{snippet_part}"
        )
        return "Open Meeting Notes →", msg

    return "Continue", "Ready when you are."


def _apply_routing(result: dict):
    """Write pre-fill values to session state and switch the nav page."""
    intent = result.get("intent")

    if intent == "email":
        st.session_state["ea_original"]      = result.get("original_email", "")
        st.session_state["ea_tone"]          = result.get("tone_hint", "Formal")
        st.session_state["ea_context"]       = result.get("context", "")
        st.session_state["asst_tone_reason"] = result.get("tone_reason", "")
        st.session_state["from_assistant"]   = "email"
        st.session_state["main_nav"]         = "✉️  Email Assistant"

    elif intent == "invoice":
        if result.get("client_name"):
            st.session_state["cn"] = result["client_name"]
        if result.get("notes"):
            st.session_state["asst_inv_notes"] = result["notes"]
        for idx, item in enumerate(result.get("items", []), start=1):
            if idx > 5:
                break
            st.session_state[f"d{idx}"] = item.get("description", "")
            if item.get("qty", 0) > 0:
                st.session_state[f"q{idx}"] = item["qty"]
            if item.get("rate", 0.0) > 0:
                st.session_state[f"r{idx}"] = float(item["rate"])
        st.session_state["from_assistant"] = "invoice"
        st.session_state["main_nav"]       = "🧾  Invoice Generator"

    elif intent == "meeting":
        if result.get("notes_snippet"):
            st.session_state["mn_notes"] = result["notes_snippet"]
        st.session_state["main_nav"] = "📝  Meeting Notes"