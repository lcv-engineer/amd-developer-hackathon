import streamlit as st


def render_agent_steps(steps: list[dict], title: str = "Agent reasoning trace") -> None:
    """Render a compact, polished agent-trace panel.

    Each step dict supports:
      title    — short step name
      detail   — one-line description / latest update
      status   — "done" | "active" | "pending"
      seconds  — optional float; shown as "(0.8s)" once status is "done"
    """
    icon  = {"done": "✓", "active": "●", "pending": "○"}
    color = {"done": "16A34A_1", "active": "1D4ED8_1", "pending": "94A3B8_1"}
    total = len(steps)

    rows = []
    for i, s in enumerate(steps, 1):
        st_status = s.get("status", "pending")
        secs      = s.get("seconds")
        time_html = (
            f"<span style='font-size:0.7rem; color:#94a3b8; margin-left:8px; "
            f"font-variant-numeric:tabular-nums;'>{secs:.1f}s</span>"
            if (st_status == "done" and isinstance(secs, (int, float))) else ""
        )
        # A subtle pulse halo only on the active row — draws the eye to the
        # currently-running step without being noisy.
        halo = (
            f"box-shadow:0 0 0 4px {color[st_status]}1a;"
            if st_status == "active" else ""
        )
        rows.append(
            f"<div style='display:flex; gap:11px; align-items:flex-start; "
            f"padding:7px 0;'>"
            f"<div style='width:24px; height:24px; border-radius:50%; "
            f"background:{color[st_status]}1a; color:{color[st_status]}; "
            f"display:flex; align-items:center; justify-content:center; "
            f"font-size:0.8rem; font-weight:700; flex-shrink:0; {halo}'>"
            f"{icon[st_status]}</div>"
            f"<div style='flex:1;'>"
            f"<div style='font-size:0.83rem; font-weight:600; color:#0f172a;'>"
            f"<span style='color:#94a3b8; font-weight:500;'>Step {i}/{total}</span>"
            f"&nbsp;·&nbsp;{s.get('title','')}{time_html}</div>"
            f"<div style='font-size:0.76rem; color:#64748b; margin-top:2px; "
            f"line-height:1.45;'>{s.get('detail','')}</div>"
            f"</div></div>"
        )

    st.markdown(
        "<div style='background:linear-gradient(180deg,F8FAFC_1 0%,FFFFFF_1 100%); "
        "border:1px solid E2E8F0_1; border-radius:11px; "
        "padding:13px 18px; margin:8px 0 14px 0;'>"
        "<div style='display:flex; justify-content:space-between; "
        "align-items:center; margin-bottom:8px;'>"
        "<div style='font-size:0.68rem; font-weight:700; color:#1d4ed8; "
        f"text-transform:uppercase; letter-spacing:0.09em;'>🤖 {title}</div>"
        "<div style='font-size:0.66rem; font-weight:600; color:#64748b; "
        "letter-spacing:0.04em;'>MULTI-STEP AGENT</div>"
        "</div>"
        + "".join(rows) +
        "<div style='border-top:1px solid F1F5F9_1; margin-top:10px; "
        "padding-top:8px; font-size:0.7rem; color:#94a3b8; "
        "display:flex; justify-content:space-between;'>"
        "<span>Powered by Mistral 7B · open-source</span>"
        "<span style='color:#f97316; font-weight:600;'>⬡ AMD-ready (ROCm)</span>"
        "</div>"
        "</div>",
        unsafe_allow_html=True,
    )