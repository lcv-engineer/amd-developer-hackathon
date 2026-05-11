import streamlit as st
from core.styles.base import CSS_BASE
from core.styles.chat import CSS_CHAT


def inject_css():
    st.markdown(
        "<style>" + CSS_BASE + CSS_CHAT + "</style>",
        unsafe_allow_html=True,
    )