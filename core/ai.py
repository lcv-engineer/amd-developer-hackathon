import streamlit as st 
from core.providers.openai import ask_openai
from core.providers.hf import ask_hf, PROVIDERS

def ask_ai(prompt: str, system: str = "") -> str:
    """Route to the active provider chosen in the sidebar toggle

    PROVIDERS[0] is the open-source Mistral path (AMD-compatible, default)
    PROVIDERS[1] is OpenAI fallback

    """
    
    if st.session_state.get("provider", PROVIDERS[0] == PROVIDERS[1]):
        return ask_openai(prompt, system)
    return ask_hf(prompt, system)