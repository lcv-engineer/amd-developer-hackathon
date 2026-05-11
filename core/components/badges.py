import streamlit as st
from core.ai import PROVIDERS


def render_model_badge():
    is_hf = st.session_state.get("provider", PROVIDERS[0]) == PROVIDERS[0]
    if is_hf:
        label = "Mistral 7B &nbsp;·&nbsp; Open-source &nbsp;·&nbsp; AMD-ready (ROCm)"
        color = "F97316_1"
        bg    = "rgba(249,115,22,0.1)"
        border= "rgba(249,115,22,0.3)"
        dot   = "F97316_1"
    else:
        label = "GPT-4o Mini &nbsp;·&nbsp; OpenAI"
        color = "60A5FA_1"
        bg    = "rgba(96,165,250,0.08)"
        border= "rgba(96,165,250,0.25)"
        dot   = "60A5FA_1"
    st.markdown(
        f"<div style='display:inline-flex;align-items:center;gap:7px;"
        f"background:{bg};border:1px solid {border};border-radius:20px;"
        f"padding:4px 12px;margin-bottom:18px;'>"
        f"<span style='width:7px;height:7px;border-radius:50%;"
        f"background:{dot};display:inline-block;'></span>"
        f"<span style='font-size:0.75rem;font-weight:600;color:{color};"
        f"letter-spacing:0.03em;'>Running: {label}</span>"
        f"</div>",
        unsafe_allow_html=True,
    )


def render_stack_ribbon() -> None:
    """Three positioning chips that telegraph the project's hackathon story:
    Agentic workflow · Open-source model · AMD-ready architecture.

    Used at the top of feature pages so judges read the value prop before they
    read the form.
    """
    chips = [
        ("🧠", "Agentic workflow",
         "Multi-step plan → reason → act loop", "1D4ED8_1", "DBEAFE_1"),
        ("🔓", "Open-source model",
         "Mistral 7B (no vendor lock-in)",      "15803D_1", "DCFCE7_1"),
        ("⬡",  "AMD-ready architecture",
         "Drop-in vLLM endpoint on ROCm / MI300X", "C2410C_1", "FFEDD5_1"),
    ]
    html = "<div style='display:flex; gap:10px; flex-wrap:wrap; margin:4px 0 14px 0;'>"
    for icon_char, label, sub, fg, bg in chips:
        html += (
            f"<div style='background:{bg}; border:1px solid {fg}33; "
            f"border-radius:10px; padding:8px 14px; display:flex; gap:10px; "
            f"align-items:center; min-width:0;'>"
            f"<div style='font-size:1.05rem;'>{icon_char}</div>"
            f"<div style='line-height:1.25;'>"
            f"<div style='font-size:0.74rem; font-weight:700; color:{fg}; "
            f"letter-spacing:0.02em;'>{label}</div>"
            f"<div style='font-size:0.7rem; color:#475569;'>{sub}</div>"
            f"</div></div>"
        )
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)