import streamlit as st
from datetime import date
from agents.invoice.page_form import render_invoice_form
from agents.invoice.page_preview import render_invoice_preview
from core.components.badges import render_model_badge, render_stack_ribbon


def invoice_page():
    st.markdown("<p class='section-title'>🧾 Invoice Generator</p>", unsafe_allow_html=True)
    render_model_badge()
    render_stack_ribbon()
    st.markdown(
        "<p class='section-sub'>"
        "Describe your services in plain English — a 3-step agent extracts, validates, "
        "and assembles the line items. Preview, then export as PDF."
        "</p>",
        unsafe_allow_html=True,
    )
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    form_values = render_invoice_form()

    st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)

    your_name   = form_values["your_name"]
    client_name = form_values["client_name"]
    items       = form_values["items"]

    if st.button("🧾 Preview Invoice", disabled=not (your_name and client_name and items)):
        st.session_state["invoice_data"] = {
            "invoice_number":  form_values["invoice_number"],
            "issue_date":      date.today().strftime("%B %d, %Y"),
            "due_date":        form_values["due_date"].strftime("%B %d, %Y"),
            "currency":        form_values["currency"],
            "your_name":       your_name,
            "your_email":      form_values["your_email"],
            "your_address":    form_values["your_address"],
            "client_name":     client_name,
            "client_email":    form_values["client_email"],
            "client_address":  form_values["client_address"],
            "items":           items,
            "subtotal":        form_values["subtotal"],
            "discount_rate":   form_values["discount_rate"],
            "discount_amount": form_values["discount_amount"],
            "tax_rate":        form_values["tax_rate"],
            "tax_amount":      form_values["tax_amount"],
            "total":           form_values["grand_total"],
            "notes":           form_values["notes"],
        }

    if "invoice_data" in st.session_state:
        render_invoice_preview(st.session_state["invoice_data"])