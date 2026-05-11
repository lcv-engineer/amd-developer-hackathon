import streamlit as st
from core.ai import PROVIDERS


def _render_provider():
    # ── AI Provider toggle ──
    st.markdown(
        "<div style='font-size:0.7rem; font-weight:600; color:#475569; "
        "text-transform:uppercase; letter-spacing:0.1em; margin-bottom:8px;'>"
        "AI Provider</div>",
        unsafe_allow_html=True,
    )
    provider = st.radio(
        label="provider",
        options=PROVIDERS,
        key="provider",
        label_visibility="collapsed",
    )

    # Dynamic status badge — Mistral (PROVIDERS[0]) is the default open-source path
    is_hf = provider == PROVIDERS[0]
    model_label = "Mistral 7B  ·  Open-source / AMD-ready" if is_hf else "GPT-4o Mini  ·  OpenAI"
    st.markdown(
        f"<div style='font-size:0.78rem; color:#64748b; margin-top:16px;'>"
        f"<span style='color:#22c55e;'>●</span>&nbsp; {model_label}"
        f"</div>",
        unsafe_allow_html=True,
    )

    # AMD ecosystem label — always visible
    st.markdown(
        "<div style='"
        "background:#1e293b; border:1px solid 334155_1; border-radius:8px;"
        "padding:10px 12px; margin-top:14px;'>"
        "<div style='font-size:0.72rem; font-weight:700; color:#f97316;"
        "text-transform:uppercase; letter-spacing:0.07em; margin-bottom:4px;'>"
        "⬡ AMD Ecosystem"
        "</div>"
        "<div style='font-size:0.75rem; color:#94a3b8; line-height:1.5;'>"
        "Powered by open-source models<br>(AMD GPU compatible)"
        "</div>"
        "</div>",
        unsafe_allow_html=True,
    )

    with st.expander("ℹ️  How AMD GPUs are used", expanded=False):
        st.markdown(
            "<div style='font-size:0.78rem; color:#94a3b8; line-height:1.6;'>"
            "<b style='color:#cbd5e1;'>ROCm + Open-source models</b><br>"
            "Models like <b style='color:#cbd5e1;'>Mistral 7B</b> are open-weights "
            "and can run locally on <b style='color:#cbd5e1;'>AMD GPUs</b> via "
            "<b style='color:#cbd5e1;'>ROCm</b> — AMD's open-source GPU compute "
            "platform (the AMD equivalent of CUDA).<br><br>"
            "This means no vendor lock-in: the same model can be self-hosted on "
            "AMD hardware at lower cost than proprietary cloud APIs."
            "</div>",
            unsafe_allow_html=True,
        )

    st.markdown("<hr style='border-color:#1e293b; margin: 20px 0;'>", unsafe_allow_html=True)
    st.markdown(
        "<div style='font-size:0.75rem; color:#475569;'>"
        "© 2025 OpsCopilot · All rights reserved</div>",
        unsafe_allow_html=True,
    )