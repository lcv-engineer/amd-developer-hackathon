import streamlit as st
from agents.social.agent import run_social_agent
from core.components.badges import render_model_badge, render_stack_ribbon


def social_page():
    st.markdown("<p class='section-title'>📣 Social Media Writer</p>", unsafe_allow_html=True)
    render_model_badge()
    render_stack_ribbon()
    st.markdown(
        "<p class='section-sub'>"
        "Describe your topic — a 3-step agent analyses your message, then writes three platform-optimised "
        "posts: LinkedIn, X (Twitter), and an email newsletter snippet."
        "</p>",
        unsafe_allow_html=True,
    )
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    demo_col, _ = st.columns([1, 4])
    with demo_col:
        if st.button("📥  Load demo topic", use_container_width=True, key="sm_demo"):
            st.session_state["sm_topic"] = (
                "We just launched our AI-powered invoice tool on AMD Instinct MI300X. "
                "It processes invoices 10x faster than a CPU-based solution and runs entirely "
                "on open-source models via ROCm."
            )
            st.session_state["sm_goal"] = "Drive signups and attract developer interest"
            st.rerun()

    topic = st.text_area("Describe your topic or announcement",
                         placeholder="e.g. We launched a new product feature that reduces churn by 30%…",
                         height=120, key="sm_topic")
    goal  = st.text_input("Goal (optional)",
                          placeholder="e.g. Drive signups, build thought leadership, announce a hire…",
                          key="sm_goal")
    run_btn = st.button("📣 Generate Posts", disabled=not (topic or "").strip(),
                        use_container_width=True)

    if run_btn and (topic or "").strip():
        st.session_state.pop("sm_result", None)
        step_slot = st.empty()
        with st.spinner("Agent working — analysing, drafting, then polishing…"):
            result = run_social_agent(topic.strip(), (goal or "").strip(), step_slot)
        st.session_state["sm_result"] = result

    if "sm_result" in st.session_state:
        posts = st.session_state["sm_result"].get("posts", {})
        st.markdown("<hr class='divider'>", unsafe_allow_html=True)

        tabs = st.tabs(["💼  LinkedIn", "🐦  X (Twitter)", "📧  Newsletter"])
        keys = ["linkedin", "x", "newsletter"]
        fnames = ["linkedin_post.txt", "x_post.txt", "newsletter_snippet.txt"]
        for tab, key, fname in zip(tabs, keys, fnames):
            with tab:
                content = posts.get(key, "")
                st.text_area(label=key, value=content, height=220, label_visibility="collapsed",
                             key=f"sm_out_{key}")
                c1, c2 = st.columns(2)
                with c1:
                    st.markdown(
                        f"<div style='font-size:0.75rem; color:#94a3b8; padding-top:6px;'>"
                        f"{len(content)} chars · {len(content.split())} words</div>",
                        unsafe_allow_html=True,
                    )
                with c2:
                    st.download_button(f"⬇️ Download", data=content, file_name=fname,
                                       mime="text/plain", use_container_width=True, key=f"dl_{key}")