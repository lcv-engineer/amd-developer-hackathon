import streamlit as st


def render_apar_form():
    """Render AP/AR form inputs and return (invoice_text, po_text, history_text, threshold)."""
    demo_col, _ = st.columns([1, 4])
    with demo_col:
        if st.button("📥  Load demo invoice", use_container_width=True, key="ap_demo"):
            st.session_state["ap_invoice"] = (
                "INVOICE\n\nVendor: CloudServe Ltd\nInvoice No: INV-2026-0847\n"
                "Invoice Date: May 5, 2026\nDue Date: May 19, 2026\nPayment Terms: Net-14\n\n"
                "Line Items:\n"
                "- Cloud hosting (April) — 1 unit @ $1,200.00 = $1,200.00\n"
                "- CDN bandwidth overage — 500 GB @ $0.08 = $40.00\n"
                "- SSL certificate renewal — 1 unit @ $120.00 = $120.00\n\n"
                "Subtotal: $1,360.00\nTax (8%): $108.80\nTotal Due: $1,468.80 USD"
            )
            st.session_state["ap_po"] = (
                "PURCHASE ORDER PO-2026-0312\n\nVendor: CloudServe Ltd\n"
                "Approved by: Finance Director\nDate: April 28, 2026\n\n"
                "Approved Line Items:\n"
                "- Cloud hosting (April) — 1 unit @ $1,200.00\n"
                "- CDN bandwidth overage — up to 600 GB @ $0.08\n"
                "- SSL certificate renewal — 1 unit @ $120.00\n\n"
                "Approved Total (excl. tax): $1,360.00"
            )
            st.session_state["ap_history"] = (
                "2026-04-05 | CloudServe Ltd | INV-2026-0701 | $1,320.40 | PAID\n"
                "2026-03-05 | CloudServe Ltd | INV-2026-0601 | $1,180.00 | PAID\n"
                "2026-04-20 | Acme Supplies  | INV-0044      | $540.00   | PAID\n"
                "2026-05-01 | SaaS Tools Inc | INV-9901      | $299.00   | PAID"
            )
            st.session_state["ap_threshold"] = 2000.0
            st.rerun()

    st.markdown("**Invoice Text**")
    invoice_text = st.text_area(
        label="invoice_text",
        placeholder=(
            "Paste the full vendor invoice — any format works.\n\n"
            "Include vendor name, invoice number, line items, amounts, and due date."
        ),
        height=200,
        label_visibility="collapsed",
        key="ap_invoice",
    )

    st.markdown("**Purchase Order (optional)**")
    po_text = st.text_area(
        label="po_text",
        placeholder=(
            "Paste the corresponding PO for 3-way matching.\n"
            "Leave blank to skip PO validation."
        ),
        height=130,
        label_visibility="collapsed",
        key="ap_po",
    )

    st.markdown("**Payment History (optional)**")
    history_text = st.text_area(
        label="history_text",
        placeholder=(
            "Paste recent AP log entries (one per line) for duplicate detection.\n"
            "Format: Date | Vendor | Invoice No | Amount | Status"
        ),
        height=110,
        label_visibility="collapsed",
        key="ap_history",
    )

    threshold = st.number_input(
        "Auto-approval threshold (amounts below this are auto-approved)",
        min_value=0.0,
        value=float(st.session_state.get("ap_threshold", 1000.0)),
        step=100.0,
        format="%.2f",
        key="ap_threshold",
    )

    run_btn = st.button(
        "💰 Run AP/AR Agent",
        disabled=not (invoice_text or "").strip(),
        use_container_width=True,
    )

    return invoice_text, po_text, history_text, threshold, run_btn