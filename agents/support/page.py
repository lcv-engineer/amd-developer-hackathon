import streamlit as st
from agents.support.agent import PRIORITY_COLORS, run_support_agent
from core.components.badges import render_model_badge, render_stack_ribbon


def support_page():
    st.markdown("<p class='section-title'>🎧 Customer Support Reply</p>", unsafe_allow_html=True)
    render_model_badge()
    render_stack_ribbon()
    st.markdown(
        "<p class='section-sub'>"
        "Paste a customer ticket — a 3-step agent classifies it, assesses priority, plans the response "
        "strategy, then writes a clear, empathetic reply."
        "</p>",
        unsafe_allow_html=True,
    )
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    demo_col, _ = st.columns([1, 4])
    with demo_col:
        if st.button("📥  Load demo ticket", use_container_width=True, key="sp_demo"):
            st.session_state["sp_ticket"] = (
                "Hi, I was charged twice this month — $49 on May 1st and again on May 3rd. "
                "I only have one account and I've never had this happen before. "
                "I need this fixed immediately and a refund for the duplicate charge. "
                "This is unacceptable and I'm considering cancelling my subscription."
            )
            st.session_state["sp_product"] = "OpsCopilot SaaS platform"
            st.rerun()

    left, right = st.columns([1, 1], gap="large")
    with left:
        product = st.text_input("Product / service name (optional)",
                                placeholder="e.g. OpsCopilot Pro, Acme CRM…", key="sp_product")
        ticket  = st.text_area("Customer ticket",
                               placeholder="Paste the customer's message, email, or support ticket…",
                               height=260, label_visibility="collapsed", key="sp_ticket")
        run_btn = st.button("🎧 Generate Reply", disabled=not (ticket or "").strip(),
                            use_container_width=True)

    with right:
        st.markdown("**AI Support Reply**")
        if run_btn and (ticket or "").strip():
            st.session_state.pop("sp_result", None)
            step_slot = st.empty()
            with st.spinner("Agent working — classifying, planning, then writing…"):
                result = run_support_agent(ticket.strip(), (product or "").strip(), step_slot)
            st.session_state["sp_result"] = result

        if "sp_result" in st.session_state:
            result = st.session_state["sp_result"]
            classification = result.get("classification", "")
            reply          = result.get("reply", "")

            priority = "P2"
            for p in ("P1", "P2", "P3"):
                if p in classification:
                    priority = p
                    break
            fg, bg, border = PRIORITY_COLORS.get(priority, PRIORITY_COLORS["P2"])

            if classification:
                st.markdown(
                    f"<div style='background:{bg}; border:1px solid {border}; border-radius:9px; "
                    f"padding:10px 16px; margin-bottom:12px; font-size:0.82rem; color:{fg}; "
                    f"font-weight:600;'>{priority} · {classification}</div>",
                    unsafe_allow_html=True,
                )

            st.text_area(label="reply_out", value=reply, height=240, label_visibility="collapsed")
            c1, c2 = st.columns(2)
            with c1:
                st.markdown(
                    f"<div style='font-size:0.75rem; color:#94a3b8; padding-top:6px;'>"
                    f"{len(reply.split())} words</div>",
                    unsafe_allow_html=True,
                )
            with c2:
                st.download_button("⬇️ Download .txt", data=reply, file_name="support_reply.txt",
                                   mime="text/plain", use_container_width=True)
        else:
            st.markdown(
                "<div style='height:280px; background:#f8fafc; border:1px dashed CBD5E1_1; "
                "border-radius:10px; display:flex; align-items:center; justify-content:center; "
                "color:#94a3b8; font-size:0.9rem;'>Your support reply will appear here</div>",
                unsafe_allow_html=True,
            )