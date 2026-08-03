import streamlit as st
from agents.email.tone_profiles import TONE_PROFILES


def render_email_form():
    """Render the email form section and return field values."""
    if st.session_state.get("from_assistant") == "email":
        tone_reason = st.session_state.pop("asst_tone_reason", "")
        detail = f" &nbsp;·&nbsp; Tone detected: <em>{tone_reason}</em>" if tone_reason else ""
        st.markdown(
            f"<div class='assistant-banner'>"
            f"⚡ <strong>Routed by Smart Assistant</strong> — form pre-filled from your request.{detail} "
            f"Review and click Generate."
            f"</div>",
            unsafe_allow_html=True,
        )
        st.session_state.pop("from_assistant", None)

    demo_col, _ = st.columns([1, 4])
    with demo_col:
        if st.button("📥  Load demo email", help="Pre-fill a realistic complaint email so you can see the agent in action.",
                     use_container_width=True, key="ea_demo"):
            st.session_state["ea_your_name"]  = "Sarah Ahmed"
            st.session_state["ea_recipient"]  = "Mr. Khan"
            st.session_state["ea_your_role"]  = "Account Manager"
            st.session_state["ea_original"]   = (
                "Dear Sarah,\n\n"
                "I am extremely disappointed. The website redesign you delivered last "
                "Friday is still showing broken images on mobile, and the contact form "
                "does not submit. We launched a campaign on Monday and are losing leads "
                "because of this. I expected far better quality.\n\n"
                "Please tell me how you intend to fix this — and quickly.\n\n"
                "Regards,\nMr. Khan"
            )
            st.session_state["ea_context"] = "apologize, commit to a fix tonight, offer a partial refund"
            st.session_state["ea_tone"]    = "Empathetic"
            st.rerun()

    n1, n2 = st.columns(2)
    with n1:
        your_name = st.text_input(
            "Your Name",
            placeholder="e.g. Sarah Ahmed",
            help="Used for the sign-off line.",
            key="ea_your_name",
        )
    with n2:
        recipient_name = st.text_input(
            "Recipient Name",
            placeholder="e.g. Mr. Khan",
            help="Used for the greeting line.",
            key="ea_recipient",
        )

    your_role = st.text_input(
        "Your Role / Title (optional)",
        placeholder="e.g. Sales Manager, Freelance Designer, CEO",
        help="Adds professional context so the agent can tailor the tone and sign-off.",
        key="ea_your_role",
    )

    st.markdown("<div style='margin-top:4px'><b>Original Email</b></div>", unsafe_allow_html=True)
    original_email = st.text_area(
        label="original",
        placeholder="Paste the email you received — I'll handle the rest.",
        height=180,
        label_visibility="collapsed",
        key="ea_original",
    )

    tone = st.selectbox(
        "Reply Tone",
        list(TONE_PROFILES.keys()),
        key="ea_tone",
    )
    st.markdown(
        f"<div style='font-size:0.82rem; color:#475569; margin-top:-8px; margin-bottom:8px; "
        f"padding: 8px 12px; background:#f1f5f9; border-left:3px solid #1D4ED8; border-radius:4px;'>"
        f"{TONE_PROFILES[tone]['description']}"
        f"</div>",
        unsafe_allow_html=True,
    )

    context = st.text_input(
        "Extra context (optional)",
        placeholder="e.g. I am unavailable Friday, please push back on the price…",
        key="ea_context",
    )

    generate = st.button(
        "✨ Write My Reply",
        disabled=not original_email.strip(),
        use_container_width=True,
    )

    return your_name, recipient_name, your_role, original_email, tone, context, generate