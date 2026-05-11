import streamlit as st
from agents.invoice.utils import _money
from agents.invoice.form_parties import render_parties_and_meta
from agents.invoice.form_items import render_line_items


def render_invoice_form() -> dict:
    """Render all invoice form sections and return a dict of form values."""
    if st.session_state.get("from_assistant") == "invoice":
        st.markdown(
            "<div class='assistant-banner'>"
            "⚡ <strong>Routed by Smart Assistant</strong> — I've pre-filled what I could. "
            "Fill in the remaining details and click Preview."
            "</div>",
            unsafe_allow_html=True,
        )
        st.session_state.pop("from_assistant", None)

    demo_col, _ = st.columns([1, 4])
    with demo_col:
        if st.button("📥  Load demo invoice", help="Pre-fill a realistic freelance invoice.",
                     use_container_width=True, key="inv_demo"):
            st.session_state["yn"] = "Acme Studios"
            st.session_state["ye"] = "billing@acme.studio"
            st.session_state["ya"] = "12 Market Street, Karachi"
            st.session_state["cn"] = "Globex Corp."
            st.session_state["ce"] = "ap@globex.com"
            st.session_state["ca"] = "200 Innovation Drive, Lahore"
            st.session_state["inv_desc_text"] = (
                "3.5 hours of brand strategy at $150/hr, "
                "logo design package $800 flat, "
                "2 hours of revisions at $120/hr, "
                "monthly hosting & maintenance $90"
            )
            st.session_state["inv_notes"] = "Payment due within 14 days. Bank transfer details on request."
            st.rerun()

    parties = render_parties_and_meta()
    currency      = parties["currency"]
    discount_rate = parties["discount_rate"]
    tax_rate      = parties["tax_rate"]

    items, subtotal, notes = render_line_items(currency)

    discount_amount = round(subtotal * discount_rate / 100, 2)
    taxable         = subtotal - discount_amount
    tax_amount      = round(taxable * tax_rate / 100, 2)
    grand_total     = round(taxable + tax_amount, 2)

    parts = [f"Subtotal: <strong style='color:#0f172a;'>{_money(subtotal, currency)}</strong>"]
    if discount_rate > 0:
        parts.append(f"Discount: <strong style='color:#dc2626;'>-{_money(discount_amount, currency)}</strong>")
    if tax_rate > 0:
        parts.append(f"Tax: <strong style='color:#0f172a;'>{_money(tax_amount, currency)}</strong>")
    parts.append(
        f"<span style='font-size:0.97rem;'>Total Due: "
        f"<strong style='color:#1d4ed8;'>{_money(grand_total, currency)}</strong></span>"
    )
    st.markdown(
        f"<div style='text-align:right; font-size:0.88rem; color:#64748b; margin-top:8px;'>"
        + "  ·  ".join(parts) + "</div>",
        unsafe_allow_html=True,
    )
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    return {
        **parties,
        "items":           items,
        "subtotal":        subtotal,
        "discount_amount": discount_amount,
        "tax_amount":      tax_amount,
        "grand_total":     grand_total,
        "notes":           notes,
    }