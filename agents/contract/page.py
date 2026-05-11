import streamlit as st
from agents.contract.agent import run_contract_agent
from core.components.badges import render_model_badge, render_stack_ribbon


def contract_page():
    st.markdown("<p class='section-title'>📄 Contract Reviewer</p>", unsafe_allow_html=True)
    render_model_badge()
    render_stack_ribbon()
    st.markdown(
        "<p class='section-sub'>"
        "Paste any contract or agreement — a 3-step agent extracts key terms, flags risky clauses, "
        "and gives you actionable negotiation recommendations."
        "</p>",
        unsafe_allow_html=True,
    )
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    demo_col, _ = st.columns([1, 4])
    with demo_col:
        if st.button("📥  Load demo contract", use_container_width=True, key="ct_demo"):
            st.session_state["ct_text"] = (
                "SERVICE AGREEMENT\n\n"
                "This agreement is between TechCorp Ltd ('Service Provider') and Globex Inc ('Client'), "
                "effective January 1, 2026.\n\n"
                "1. SERVICES: Provider will deliver software development services as directed by Client.\n"
                "2. PAYMENT: Client shall pay $15,000/month, net-60 payment terms. Late payments incur 5% "
                "monthly penalty compounding from day 1.\n"
                "3. LIABILITY: Provider's total liability shall not exceed one (1) month's fees. Client may "
                "seek unlimited damages for data breaches caused by Provider.\n"
                "4. IP OWNERSHIP: All work product, inventions, and IP created during this engagement shall "
                "belong solely to Client, including pre-existing tools used by Provider.\n"
                "5. TERMINATION: Client may terminate with 7 days notice. Provider requires 90 days notice.\n"
                "6. NON-COMPETE: Provider shall not work with any Client competitor for 2 years globally.\n"
                "7. GOVERNING LAW: Delaware, USA."
            )
            st.rerun()

    left, right = st.columns([1, 1], gap="large")
    with left:
        contract_text = st.text_area(
            label="Contract text",
            placeholder="Paste your contract, NDA, service agreement, or any legal document…",
            height=340,
            label_visibility="collapsed",
            key="ct_text",
        )
        run_btn = st.button("📄 Review Contract", disabled=not (contract_text or "").strip(),
                            use_container_width=True)

    with right:
        st.markdown("**AI Review Report**")
        if run_btn and (contract_text or "").strip():
            st.session_state.pop("ct_result", None)
            step_slot = st.empty()
            with st.spinner("Agent working — extracting, flagging risks, then writing review…"):
                result = run_contract_agent(contract_text.strip(), step_slot)
            st.session_state["ct_result"] = result

        if "ct_result" in st.session_state:
            result = st.session_state["ct_result"]
            risks   = result.get("risks", [])
            summary = result.get("summary", "")

            high = sum(1 for r in risks if isinstance(r, dict) and r.get("risk") == "high")
            med  = sum(1 for r in risks if isinstance(r, dict) and r.get("risk") == "medium")
            if risks:
                badge_color = "DC2626_1" if high else "D97706_1"
                badge_bg    = "FEF2F2_1" if high else "FFFBEB_1"
                badge_border= "FCA5A5_1" if high else "FCD34D_1"
                st.markdown(
                    f"<div style='background:{badge_bg}; border:1px solid {badge_border}; "
                    f"border-radius:9px; padding:10px 16px; margin-bottom:12px; "
                    f"font-size:0.83rem; color:{badge_color}; font-weight:600;'>"
                    f"⚠️  {len(risks)} clause(s) flagged — {high} high-risk, {med} medium-risk"
                    f"</div>",
                    unsafe_allow_html=True,
                )
            st.markdown(summary)
            st.download_button("⬇️ Download review .txt", data=summary,
                               file_name="contract_review.txt", mime="text/plain",
                               use_container_width=True)
        else:
            st.markdown(
                "<div style='height:340px; background:#f8fafc; border:1px dashed CBD5E1_1; "
                "border-radius:10px; display:flex; align-items:center; justify-content:center; "
                "color:#94a3b8; font-size:0.9rem;'>Your contract review will appear here</div>",
                unsafe_allow_html=True,
            )