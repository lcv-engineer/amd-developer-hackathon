import streamlit as st


def render_analysis_badge(analysis: dict):
    """Render the AI analysis badge (email type, tone, urgency, confidence, key points)."""
    if not analysis:
        return

    email_type = analysis.get("type", "").replace("-", " ").title()
    tone_used  = analysis.get("tone_applied", "")
    urgency    = analysis.get("urgency", "").lower()
    confidence = analysis.get("confidence", "").lower()
    key_points = analysis.get("key_points", [])

    urgency_color = {"high": "#DC2626", "medium": "#D97706", "low": "#16A34A"}.get(urgency, "#64748B")
    urgency_bg    = {"high": "#FEF2F2", "medium": "#FFFBEB", "low": "#F0FDF4"}.get(urgency, "#F8FAFC")

    conf_color = {"high": "#15803D", "medium": "#B45309", "low": "#DC2626"}.get(confidence, "#64748B")
    conf_bg    = {"high": "#DCFCE7", "medium": "#FEF9C3", "low": "#FEE2E2"}.get(confidence, "#F1F5F9")

    kp_chips = "".join(
        f"<span style='background:#e0e7ff; color:#3730a3; font-size:0.72rem; "
        f"font-weight:600; padding:3px 10px; border-radius:20px; "
        f"white-space:nowrap;'>{pt}</span>"
        for pt in key_points[:3]
    )

    conf_badge = (
        f"<span style='background:{conf_bg}; color:{conf_color}; font-size:0.75rem; "
        f"font-weight:700; padding:4px 12px; border-radius:20px; "
        f"border:1px solid {conf_color}33;'>"
        f"● {confidence.title()} Confidence"
        f"</span>"
    ) if confidence else ""

    st.markdown(
        f"""
        <div style="background:#f8fafc; border:1px solid #E2E8F0; border-radius:10px;
                    padding:14px 18px; margin-bottom:12px;">
            <div style="font-size:0.68rem; font-weight:700; color:#64748b;
                        text-transform:uppercase; letter-spacing:0.09em; margin-bottom:8px;">
                ⚡ AI understood your email as
            </div>
            <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap; margin-bottom:8px;">
                <span style="background:#dbeafe; color:#1d4ed8; font-size:0.75rem;
                             font-weight:700; padding:4px 12px; border-radius:20px;">
                    {email_type}
                </span>
                {conf_badge}
                <span style="background:#f0fdf4; color:#15803d; font-size:0.75rem;
                             font-weight:600; padding:4px 12px; border-radius:20px;">
                    Tone: {tone_used}
                </span>
                <span style="background:{urgency_bg}; color:{urgency_color}; font-size:0.75rem;
                             font-weight:600; padding:4px 12px; border-radius:20px;">
                    Urgency: {urgency.title()}
                </span>
            </div>
            {"<div style='display:flex; gap:6px; flex-wrap:wrap;'>" + kp_chips + "</div>" if kp_chips else ""}
        </div>
        """,
        unsafe_allow_html=True,
    )