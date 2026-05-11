import streamlit as st
from agents.email.tone_profiles import TONE_PROFILES
from agents.email.form import render_email_form
from agents.email.result import render_email_result
from agents.email.agent import run_email_agent
from core.components.badges import render_model_badge, render_stack_ribbon


def email_page():
    st.markdown("<p class='section-title'>✉️ Email Assistant</p>", unsafe_allow_html=True)
    render_model_badge()
    render_stack_ribbon()
    st.markdown(
        "<p class='section-sub'>"
        "A 3-step agent reads your email, plans a strategy, then writes the reply — "
        "all running on an open-source Mistral 7B model that's deployable on AMD GPUs."
        "</p>",
        unsafe_allow_html=True,
    )
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    left, right = st.columns([1, 1], gap="large")

    with left:
        your_name, recipient_name, your_role, original_email, tone, context, generate = render_email_form()

    with right:
        st.markdown("**AI-Generated Reply**")

        if generate and original_email.strip():
            st.session_state.pop("email_reply", None)
            st.session_state.pop("email_parsed", None)

            step_slot = st.empty()
            with st.spinner("Agent working — analyzing, planning, then writing…"):
                reply = run_email_agent(
                    original_email=original_email,
                    tone=tone,
                    your_name=your_name,
                    recipient_name=recipient_name,
                    context=context,
                    your_role=your_role,
                    step_slot=step_slot,
                )
            render_email_result(reply)

        elif "email_parsed" in st.session_state:
            render_email_result(st.session_state["email_reply"])

        else:
            st.markdown(
                """
                <div style="height:340px; background:#f8fafc; border:1px dashed CBD5E1_1;
                            border-radius:10px; display:flex; align-items:center;
                            justify-content:center; color:#94a3b8; font-size:0.9rem;">
                    Your polished reply will appear here
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown("**Tone Guide**")
    tg1, tg2, tg3, tg4 = st.columns(4)
    for col, (t_name, t_data) in zip([tg1, tg2, tg3, tg4], TONE_PROFILES.items()):
        with col:
            st.markdown(
                f"<div style='font-size:0.8rem;'>"
                f"<strong>{t_name}</strong><br>"
                f"<span style='color:#64748b;'>{t_data['description']}</span>"
                f"</div>",
                unsafe_allow_html=True,
            )