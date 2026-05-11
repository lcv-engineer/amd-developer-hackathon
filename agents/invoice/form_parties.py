import streamlit as st
from datetime import date


def render_parties_and_meta() -> dict:
    """Render party fields and invoice meta. Returns dict of those values."""
    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.markdown("<div class='step-label'>From (You)</div>", unsafe_allow_html=True)
        your_name    = st.text_input("Your Name / Business", placeholder="Acme Studios",          key="yn")
        your_email   = st.text_input("Your Email",           placeholder="hello@acme.com",         key="ye")
        your_address = st.text_input("Address (optional)",   placeholder="123 Main St, Karachi",   key="ya")
    with col2:
        st.markdown("<div class='step-label'>Bill To (Client)</div>", unsafe_allow_html=True)
        client_name    = st.text_input("Client Name",              placeholder="John Doe",           key="cn")
        client_email   = st.text_input("Client Email",             placeholder="john@example.com",   key="ce")
        client_address = st.text_input("Client Address (optional)", placeholder="456 Oak Ave, Lahore", key="ca")

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    m1, m2, m3, m4, m5 = st.columns([2, 1, 1, 1, 1])
    with m1:
        invoice_number = st.text_input(
            "Invoice Number",
            value=f"INV-{date.today().strftime('%Y%m%d')}-001",
        )
    with m2:
        currency = st.selectbox("Currency", ["USD", "EUR", "GBP", "PKR"])
    with m3:
        due_date = st.date_input("Due Date", value=date.today())
    with m4:
        discount_rate = st.number_input("Discount %", min_value=0.0, max_value=100.0, value=0.0, format="%.1f")
    with m5:
        tax_rate = st.number_input("Tax %", min_value=0.0, max_value=100.0, value=0.0, format="%.1f")

    return {
        "your_name":      your_name,
        "your_email":     your_email,
        "your_address":   your_address,
        "client_name":    client_name,
        "client_email":   client_email,
        "client_address": client_address,
        "invoice_number": invoice_number,
        "currency":       currency,
        "due_date":       due_date,
        "discount_rate":  discount_rate,
        "tax_rate":       tax_rate,
    }