import streamlit as st
from routing.intent import route_request
from routing.actions import QUICK_CHIPS
from agents.assistant.chat import render_chat_thread
from agents.assistant.how_it_works import render_how_it_works
from core.components.badges import render_model_badge


def assistant_page():
    # ── Header ──
    st.markdown(
        """
        <div style="margin-bottom:6px;">
            <div style="font-size:1.65rem; font-weight:700; color:#0f172a; letter-spacing:-0.4px;">
                Hey there 👋
            </div>
            <div style="font-size:1rem; color:#64748b; margin-top:5px; line-height:1.5;">
                I'm OpsCopilot — your operations assistant.<br>
                Tell me what you need and I'll handle it.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_model_badge()
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    # ── Chat thread — show history if any ──
    has_history = "asst_last_input" in st.session_state
    if has_history:
        render_chat_thread()

    # ── Input area — always shown ──
    st.markdown(
        "<div style='font-size:0.78rem; font-weight:600; color:#64748b; "
        "text-transform:uppercase; letter-spacing:0.07em; margin-bottom:10px;'>"
        "Quick actions</div>",
        unsafe_allow_html=True,
    )

    chip_cols = st.columns(len(QUICK_CHIPS))
    for col, (label, starter) in zip(chip_cols, QUICK_CHIPS.items()):
        with col:
            if st.button(label, use_container_width=True):
                st.session_state["asst_input"] = starter
                for k in ["asst_pending", "asst_result", "asst_last_input"]:
                    st.session_state.pop(k, None)
                st.rerun()

    user_input = st.text_area(
        label="Your message",
        key="asst_input",
        placeholder=(
            "Try something like:\n"
            "• Paste an email and say 'write a formal reply'\n"
            "• 'Invoice Acme Corp — 3 hrs logo design at $120/hr'\n"
            "• 'How do I follow up without sounding pushy?'"
        ),
        height=150,
        label_visibility="collapsed",
    )

    send_col, _ = st.columns([1, 5])
    with send_col:
        send = st.button(
            "Send  →",
            disabled=not (user_input or "").strip(),
            use_container_width=True,
        )

    # ── Handle send ──
    if send and (user_input or "").strip():
        for k in ["asst_pending", "asst_result"]:
            st.session_state.pop(k, None)
        st.session_state["asst_last_input"] = user_input.strip()

        with st.spinner("On it — reading your request now…"):
            result = route_request(user_input.strip())

        intent     = result.get("intent",     "general")
        confidence = result.get("confidence", "medium")

        if intent in ("email", "invoice", "meeting") and confidence != "low":
            st.session_state["asst_pending"] = result
        else:
            st.session_state["asst_result"] = result

        st.rerun()

    # ── "How it works" — only on the very first visit ──
    if not has_history:
        render_how_it_works()