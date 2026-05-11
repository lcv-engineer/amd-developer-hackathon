import streamlit as st
from agents.invoice.utils import _money
from agents.invoice.agent import run_invoice_agent


def render_line_items(currency: str) -> tuple:
    """Render AI-extract widget and line items rows. Returns (items, subtotal, discount_amount, tax_amount, grand_total, notes)."""
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown("**Describe Your Services** *(optional — AI will extract line items)*")
    desc_text = st.text_area(
        label="service_desc",
        placeholder=(
            "e.g. '3 hours of web design at $150/hr, logo package $400 flat fee, "
            "monthly hosting $80' — I'll turn this into itemised rows automatically."
        ),
        height=90,
        label_visibility="collapsed",
        key="inv_desc_text",
    )
    if st.button("⚡ Extract Items from Text", disabled=not desc_text.strip()):
        step_slot = st.empty()
        with st.spinner("Agent working — extracting, validating, then preparing rows…"):
            parsed = run_invoice_agent(desc_text.strip(), currency, step_slot)
        if parsed:
            for idx, item in enumerate(parsed[:5], start=1):
                st.session_state[f"d{idx}"] = item["description"]
                st.session_state[f"q{idx}"] = float(item["qty"])
                st.session_state[f"r{idx}"] = float(item["rate"])
            for idx in range(len(parsed) + 1, 6):
                st.session_state[f"d{idx}"] = ""
                st.session_state[f"q{idx}"] = 0.0
                st.session_state[f"r{idx}"] = 0.0
            st.success(f"Done — {len(parsed)} item(s) ready. Give them a quick look below.")
            st.rerun()
        else:
            st.warning("Hmm, I couldn't pick those out. Try adding prices or quantities and I'll handle the rest.")

    st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)
    st.markdown("**Line Items**")
    st.caption("Decimals are fine — 1.5 means an hour and a half.")

    h1, h2, h3, h4 = st.columns([4, 1, 1, 1])
    for col, label in zip([h1, h2, h3, h4], ["Description", "Qty", f"Unit Rate ({currency})", "Subtotal"]):
        col.markdown(
            f"<div style='font-size:0.74rem; font-weight:600; color:#64748b; "
            f"text-transform:uppercase; letter-spacing:0.04em;'>{label}</div>",
            unsafe_allow_html=True,
        )

    items = []
    for i in range(1, 6):
        c1, c2, c3, c4 = st.columns([4, 1, 1, 1])
        with c1:
            desc = st.text_input("desc", placeholder=f"Service or product #{i}",
                                 key=f"d{i}", label_visibility="collapsed")
        with c2:
            qty = st.number_input("qty", min_value=0.0, value=0.0, step=0.5,
                                  format="%.2f", key=f"q{i}", label_visibility="collapsed")
        with c3:
            rate = st.number_input("rate", min_value=0.0, value=0.0,
                                   format="%.2f", key=f"r{i}", label_visibility="collapsed")
        with c4:
            sub = qty * rate
            st.markdown(
                f"<div style='padding-top:8px; font-size:0.9rem; color:#0f172a; font-weight:600;'>"
                f"{_money(sub, currency)}</div>",
                unsafe_allow_html=True,
            )
        if desc.strip() and qty > 0:
            items.append({
                "description": desc.strip(),
                "qty":   round(qty,  2),
                "rate":  round(rate, 2),
                "total": round(qty * rate, 2),
            })

    subtotal        = sum(it["total"] for it in items)

    if "asst_inv_notes" in st.session_state and "inv_notes" not in st.session_state:
        st.session_state["inv_notes"] = st.session_state.pop("asst_inv_notes")

    notes = st.text_area(
        "Notes & Payment Instructions (optional)",
        placeholder="Bank account details, payment method, late fee policy, thank-you message…",
        height=90,
        key="inv_notes",
    )

    return items, subtotal, notes