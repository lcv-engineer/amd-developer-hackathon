import streamlit as st


def render_how_it_works():
    """Render the 'How it works' section shown on first visit."""
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown(
        "<div style='font-size:0.78rem; font-weight:600; color:#64748b; "
        "text-transform:uppercase; letter-spacing:0.07em; margin-bottom:14px;'>"
        "How it works</div>",
        unsafe_allow_html=True,
    )
    h1, h2, h3 = st.columns(3, gap="large")
    for col, step, text in [
        (h1, "1 · Describe",
         "Type anything — paste an email, describe an invoice, or ask a business question."),
        (h2, "2 · I understand",
         "I read your message, detect your intent, and confirm what I'm about to do."),
        (h3, "3 · Open the tool",
         "Click the button in my reply and the right form opens — pre-filled and ready."),
    ]:
        with col:
            st.markdown(f"<div class='step-label'>{step}</div>", unsafe_allow_html=True)
            st.markdown(
                f"<span style='font-size:0.88rem; color:#64748b; line-height:1.5;'>{text}</span>",
                unsafe_allow_html=True,
            )