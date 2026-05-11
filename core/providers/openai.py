import streamlit as st
from openai import OpenAI


def ask_openai(prompt: str, system: str = "") -> str:
    """Send a prompt to OpenAI GPT-4o Mini."""
    api_key = st.secrets.get("OPENAI_API_KEY", "")
    if not api_key or api_key == "paste-your-key-here":
        st.error(
            "⚠️  OpenAI key missing. "
            "Add `OPENAI_API_KEY` to **.streamlit/secrets.toml** and restart."
        )
        st.stop()

    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            max_tokens=1024,
            messages=[
                {"role": "system", "content": system or "You are a helpful business assistant."},
                {"role": "user",   "content": prompt},
            ],
        )
        return response.choices[0].message.content
    except Exception as e:
        err = str(e)
        if "429" in err or "quota" in err.lower() or "RateLimitError" in err:
            st.error("⚠️  OpenAI rate limit hit. Wait a moment and try again.")
        elif "401" in err or "Incorrect API key" in err:
            st.error("⚠️  Invalid API key. Double-check `OPENAI_API_KEY` in secrets.toml.")
        elif "insufficient_quota" in err:
            st.error("⚠️  OpenAI quota exceeded. Check your usage at platform.openai.com.")
        else:
            st.error(f"⚠️  OpenAI error: {e}")
        st.stop()