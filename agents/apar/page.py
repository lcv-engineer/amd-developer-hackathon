import streamlit as st
import time
from agents.apar.agent import run_apar_agent
from agents.apar.page_form import render_apar_form
from agents.apar.page_results import render_apar_results
from core.components.badges import render_model_badge, render_stack_ribbon


def apar_page():
    st.markdown("<p class='section-title'>💰 AP/AR Automation Agent</p>", unsafe_allow_html=True)
    render_model_badge()
    render_stack_ribbon()
    st.markdown(
        "<p class='section-sub'>"
        "Paste any vendor invoice — a 4-step agent extracts line items, matches against your PO, "
        "detects duplicate payments, then auto-routes for approval. "
        "What takes an AP clerk 10-15 minutes happens in seconds."
        "</p>",
        unsafe_allow_html=True,
    )
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    left, right = st.columns([9, 11], gap="large")

    with left:
        invoice_text, po_text, history_text, threshold, run_btn = render_apar_form()

    with right:
        if run_btn and (invoice_text or "").strip():
            st.session_state.pop("ap_result", None)
            step_slot = st.empty()
            t_start = time.perf_counter()
            with st.spinner("Agent working — extracting, matching, checking, routing…"):
                result = run_apar_agent(
                    (invoice_text or "").strip(),
                    (po_text or "").strip(),
                    (history_text or "").strip(),
                    float(threshold or 0),
                    step_slot,
                )
            result["_elapsed"] = time.perf_counter() - t_start
            st.session_state["ap_result"] = result

        if "ap_result" in st.session_state:
            render_apar_results(st.session_state["ap_result"])
        else:
            st.markdown(
                "<div style='height:420px; background:#f8fafc; border:1px dashed CBD5E1_1; "
                "border-radius:10px; display:flex; flex-direction:column; align-items:center; "
                "justify-content:center; gap:10px; color:#94a3b8; font-size:0.9rem; text-align:center;'>"
                "<div style='font-size:2rem;'>💰</div>"
                "<div>AP/AR results will appear here</div>"
                "<div style='font-size:0.78rem; max-width:260px; line-height:1.5;'>"
                "Paste an invoice on the left and click Run AP/AR Agent</div>"
                "</div>",
                unsafe_allow_html=True,
            )