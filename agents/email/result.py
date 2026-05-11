import streamlit as st
from agents.email.output_parser import parse_email_output
from agents.email.result_badge import render_analysis_badge


def render_email_result(raw_output: str):
    """Display the parsed email result (subject, body, analysis badge)."""
    parsed = parse_email_output(raw_output)
    st.session_state["email_reply"]  = raw_output
    st.session_state["email_parsed"] = parsed

    render_analysis_badge(parsed.get("analysis", {}))

    if parsed["subject"]:
        st.markdown(
            f"<div style='background:#eff6ff; border:1px solid BFDBFE_1; "
            f"border-left:4px solid 1D4ED8_1; border-radius:7px; "
            f"padding:10px 16px; margin-bottom:10px;'>"
            f"<span style='font-size:0.7rem; font-weight:700; color:#1d4ed8; "
            f"text-transform:uppercase; letter-spacing:0.07em;'>Subject</span><br>"
            f"<span style='font-size:0.93rem; font-weight:600; color:#0f172a;'>"
            f"{parsed['subject']}</span>"
            f"</div>",
            unsafe_allow_html=True,
        )

    body = parsed["body"]
    st.text_area(label="reply_out", value=body, height=300, label_visibility="collapsed")

    word_count = len(body.split())
    read_secs  = max(1, round(word_count / 238 * 60))
    read_time  = f"{read_secs}s read" if read_secs < 60 else f"{read_secs // 60}m {read_secs % 60}s read"
    st.markdown(
        f"<div style='font-size:0.75rem; color:#94a3b8; text-align:right; "
        f"margin-top:4px;'>{word_count} words · {read_time}</div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        "<div style='font-size:0.78rem; color:#cbd5e1; text-align:center; "
        "margin-top:14px; letter-spacing:0.03em;'>"
        "unstructured input &nbsp;→&nbsp; "
        "<span style='color:#1d4ed8; font-weight:600;'>professional response</span>"
        " &nbsp;in seconds"
        "</div>",
        unsafe_allow_html=True,
    )

    full_text = f"Subject: {parsed['subject']}\n\n{body}" if parsed["subject"] else body
    dl1, dl2 = st.columns(2)
    with dl1:
        st.download_button(
            label="⬇️ Download .txt",
            data=full_text,
            file_name="email_reply.txt",
            mime="text/plain",
            use_container_width=True,
        )
    with dl2:
        if st.button("📋 Select all to copy", use_container_width=True):
            pass