import streamlit as st


def _render_nav() -> str:
    st.markdown(
        """
        <div style="padding: 8px 0 24px 0;">
            <div style="font-size:1.25rem; font-weight:700; color:#f1f5f9; letter-spacing:-0.3px;">
                ⚡ OpsCopilot
            </div>
            <div style="font-size:0.78rem; color:#64748b; margin-top:4px;">
                AI Copilot for Operations
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        "<div style='font-size:0.7rem; font-weight:600; color:#475569; "
        "text-transform:uppercase; letter-spacing:0.1em; margin-bottom:8px;'>"
        "Navigation</div>",
        unsafe_allow_html=True,
    )

    page = st.radio(
        label="nav",
        options=[
            "💬  Assistant",
            "🏠  Dashboard",
            "✉️  Email Assistant",
            "🧾  Invoice Generator",
            "📝  Meeting Notes",
            "📄  Contract Reviewer",
            "📣  Social Media Writer",
            "💼  Job Description",
            "🎧  Support Reply",
            "💰  AP/AR Agent",
        ],
        key="main_nav",
        label_visibility="collapsed",
    )

    st.markdown("<hr style='border-color:#1e293b; margin: 24px 0;'>", unsafe_allow_html=True)
    return page