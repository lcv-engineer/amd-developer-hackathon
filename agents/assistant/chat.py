import streamlit as st
from routing.actions import _routing_message, _apply_routing


def render_chat_thread():
    """Render the chat history (user bubble + BizAI bubble + action buttons)."""
    user_msg = st.session_state["asst_last_input"]

    st.markdown("<div class='chat-thread'>", unsafe_allow_html=True)

    # User bubble
    st.markdown(
        f"<div class='user-bubble'>"
        f"<div class='user-bubble-inner'>{user_msg}</div>"
        f"</div>",
        unsafe_allow_html=True,
    )

    # BizAI response bubble
    if "asst_pending" in st.session_state:
        # ── Routing confirmation ──
        pending = st.session_state["asst_pending"]
        btn_label, msg = _routing_message(pending)

        # Render the BizAI bubble + confirmation card
        st.markdown(
            f"""
            <div class='bizai-row'>
                <div class='bizai-avatar'>⚡</div>
                <div class='bizai-bubble'>
                    <div class='routing-confirm'>
                        <div class='rc-tag'>✅ Understood</div>
                        <div class='rc-title'>{msg}</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Action buttons below the bubble
        st.markdown("<div style='margin-left:44px; margin-top:10px;'>", unsafe_allow_html=True)
        a1, a2, _ = st.columns([1.4, 1, 3])
        with a1:
            if st.button(btn_label, use_container_width=True):
                _apply_routing(pending)
                st.session_state.pop("asst_pending",    None)
                st.session_state.pop("asst_last_input", None)
                st.rerun()
        with a2:
            if st.button("✕ Start over", use_container_width=True):
                for k in ["asst_pending", "asst_result", "asst_last_input", "asst_input"]:
                    st.session_state.pop(k, None)
                st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    elif "asst_result" in st.session_state:
        # ── General answer or clarification ──
        result   = st.session_state["asst_result"]
        response = result.get("response", "")
        is_clarify = result.get("confidence") == "low"

        inner_class = "clarify-card" if is_clarify else ""
        icon = "🤔" if is_clarify else "💬"

        st.markdown(
            f"""
            <div class='bizai-row'>
                <div class='bizai-avatar'>{icon}</div>
                <div class='bizai-bubble'>
                    {"<div class='clarify-card'>" if is_clarify else ""}
                    {response}
                    {"</div>" if is_clarify else ""}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Follow-up nudge
        st.markdown(
            "<div style='margin-left:44px; margin-top:8px; font-size:0.8rem; color:#94a3b8;'>"
            "Ask me anything else above, or jump straight to a tool from the sidebar."
            "</div>",
            unsafe_allow_html=True,
        )

    st.markdown("</div>", unsafe_allow_html=True)  # close .chat-thread
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)