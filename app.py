"""
OpsCopilot
==========
AI agent for daily business operations.

Pages:
  Dashboard        — overview and quick-start cards
  Email Assistant  — generate professional email replies
  Invoice Generator — create clean, ready-to-send invoices
"""

import streamlit as st

# ─────────────────────────────────────────────
# PAGE CONFIG  (must be the very first Streamlit call)
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="OpsCopilot",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

from core.styles.inject import inject_css
from core.components.sidebar import render_sidebar
from agents.assistant.page import assistant_page
from agents.dashboard.page import dashboard_page
from agents.email.page import email_page
from agents.invoice.page import invoice_page
from agents.meeting.page import meeting_page
from agents.contract.page import contract_page
from agents.social.page import social_page
from agents.jd.page import jd_page
from agents.support.page import support_page
from agents.apar.page import apar_page


def main():
    inject_css()

    # Default landing page is the Smart Assistant
    if "main_nav" not in st.session_state:
        st.session_state["main_nav"] = "💬  Assistant"

    page = render_sidebar()

    if page == "💬  Assistant":
        assistant_page()
    elif page == "🏠  Dashboard":
        dashboard_page()
    elif page == "✉️  Email Assistant":
        email_page()
    elif page == "🧾  Invoice Generator":
        invoice_page()
    elif page == "📝  Meeting Notes":
        meeting_page()
    elif page == "📄  Contract Reviewer":
        contract_page()
    elif page == "📣  Social Media Writer":
        social_page()
    elif page == "💼  Job Description":
        jd_page()
    elif page == "🎧  Support Reply":
        support_page()
    elif page == "💰  AP/AR Agent":
        apar_page()


if __name__ == "__main__":
    main()