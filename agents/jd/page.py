import streamlit as st
from agents.jd.agent import run_jd_agent
from core.components.badges import render_model_badge, render_stack_ribbon


def jd_page():
    st.markdown("<p class='section-title'>💼 Job Description Generator</p>", unsafe_allow_html=True)
    render_model_badge()
    render_stack_ribbon()
    st.markdown(
        "<p class='section-sub'>"
        "Describe the role in plain language — a 3-step agent analyses the position, structures all sections, "
        "and writes a complete, publish-ready job description."
        "</p>",
        unsafe_allow_html=True,
    )
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    demo_col, _ = st.columns([1, 4])
    with demo_col:
        if st.button("📥  Load demo role", use_container_width=True, key="jd_demo"):
            st.session_state["jd_role"] = "Senior ML Engineer"
            st.session_state["jd_team"] = "AI Platform team (5 engineers), reports to CTO"
            st.session_state["jd_ctx"]  = (
                "We build AI inference infrastructure on AMD GPUs. "
                "This hire will own our vLLM deployment pipeline and help "
                "customers fine-tune open-source models on ROCm. "
                "Remote-friendly, Series B startup, $140-180k."
            )
            st.rerun()

    role = st.text_input("Role title", placeholder="e.g. Senior Backend Engineer, Product Designer…",
                         key="jd_role")
    team = st.text_input("Team / reporting line (optional)",
                         placeholder="e.g. 4-person platform team, reports to VP Engineering",
                         key="jd_team")
    ctx  = st.text_area("Additional context",
                        placeholder="Describe the stack, company stage, comp range, remote policy, "
                                    "what makes this role unique…",
                        height=120, key="jd_ctx")
    run_btn = st.button("💼 Generate JD", disabled=not (role or "").strip(), use_container_width=True)

    if run_btn and (role or "").strip():
        st.session_state.pop("jd_result", None)
        step_slot = st.empty()
        with st.spinner("Agent working — analysing, structuring, then writing…"):
            result = run_jd_agent(role.strip(), (team or "").strip(), (ctx or "").strip(), step_slot)
        st.session_state["jd_result"] = result

    if "jd_result" in st.session_state:
        jd = st.session_state["jd_result"].get("jd", "")
        st.markdown("<hr class='divider'>", unsafe_allow_html=True)
        st.markdown(jd)
        st.download_button("⬇️ Download JD .txt", data=jd, file_name="job_description.txt",
                           mime="text/plain", use_container_width=True)