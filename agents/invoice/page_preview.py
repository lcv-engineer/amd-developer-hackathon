import streamlit as st
from agents.invoice.html_renderer import build_invoice_html
from agents.invoice.txt_renderer import build_invoice_txt
from agents.invoice.pdf import generate_invoice_pdf


def render_invoice_preview(d: dict):
    """Display HTML preview and download buttons for the invoice."""
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown("**Invoice Preview**")
    st.markdown(build_invoice_html(d), unsafe_allow_html=True)

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

    dl1, dl2, _ = st.columns([1, 1, 3])
    with dl1:
        st.download_button(
            label="⬇️ Download PDF",
            data=generate_invoice_pdf(d),
            file_name=f"invoice_{d['invoice_number']}.pdf",
            mime="application/pdf",
            use_container_width=True,
        )
    with dl2:
        st.download_button(
            label="⬇️ Download .txt",
            data=build_invoice_txt(d),
            file_name=f"invoice_{d['invoice_number']}.txt",
            mime="text/plain",
            use_container_width=True,
        )