import streamlit as st
from core.components.sidebar_nav import _render_nav
from core.components.sidebar_provider import _render_provider


def render_sidebar() -> str:
    with st.sidebar:
        page = _render_nav()
        _render_provider()
    return page