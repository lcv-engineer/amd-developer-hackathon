import streamlit as st


def render_po_dup_email(r: dict):
    """Render PO matching, duplicate check, and notification email sections."""
    decision    = r.get("decision", "APPROVE")
    currency    = r.get("currency", "USD")
    total_amt   = r.get("total_amount", 0)
    vendor      = r.get("vendor", "")
    inv_number  = r.get("inv_number", "")
    due_date    = r.get("due_date", "")
    mismatches  = r.get("mismatches", [])
    dup_risk    = r.get("dup_risk", "none")
    match_status = r.get("match_status", "no_po")

    if match_status != "no_po":
        ms_styles = {
            "match":    ("16A34A_1", "F0FDF4_1", "86EFAC_1", "✓ PO MATCH"),
            "partial":  ("D97706_1", "FFFBEB_1", "FCD34D_1", "⚠️ PARTIAL MATCH"),
            "mismatch": ("DC2626_1", "FEF2F2_1", "FCA5A5_1", "✗ PO MISMATCH"),
        }
        mfg, _, _, mlabel = ms_styles.get(match_status, ms_styles["partial"])
        with st.expander(f"🔍 PO Matching — {mlabel}", expanded=match_status != "match"):
            if mismatches:
                for m in mismatches:
                    if not isinstance(m, dict):
                        continue
                    sev   = m.get("severity", "medium")
                    sfg   = {"high": "DC2626_1", "medium": "D97706_1", "low": "16A34A_1"}.get(sev, "64748B_1")
                    st.markdown(
                        f"<div style='padding:8px 12px; background:#f8fafc; border-left:3px solid {sfg}; "
                        f"border-radius:0 6px 6px 0; margin-bottom:6px; font-size:0.82rem;'>"
                        f"<b style='color:{sfg};'>{sev.upper()}</b> · <b>{m.get('field','')}</b><br>"
                        f"Invoice: {m.get('invoice_value','')} &nbsp;·&nbsp; PO: {m.get('po_value','')}"
                        f"</div>",
                        unsafe_allow_html=True,
                    )
            else:
                st.markdown(
                    f"<div style='color:{mfg}; font-size:0.85rem; padding:4px 0;'>"
                    f"{r.get('po_summary', 'All items match the PO.')}</div>",
                    unsafe_allow_html=True,
                )

    dup_styles = {
        "none": ("16A34A_1", "✓ No duplicate found"),
        "low":  ("D97706_1", "⚠️ Low duplicate risk"),
        "high": ("DC2626_1", "🚫 High duplicate risk"),
    }
    dfg, dlabel = dup_styles.get(dup_risk, dup_styles["none"])
    with st.expander(f"🔁 Duplicate Check — {dlabel}", expanded=dup_risk == "high"):
        st.markdown(
            f"<div style='color:{dfg}; font-size:0.85rem;'>{r.get('dup_reason','')}</div>",
            unsafe_allow_html=True,
        )
        if r.get("dup_matched"):
            st.markdown(
                f"<div style='font-size:0.8rem; color:#64748b; margin-top:4px;'>"
                f"Matched entry: {r['dup_matched']}</div>",
                unsafe_allow_html=True,
            )

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown("*📧 Draft Notification Email*")
    approval_email = r.get("approval_email", "")
    st.text_area(
        label="ap_email_out",
        value=approval_email,
        height=180,
        label_visibility="collapsed",
    )
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            f"<div style='font-size:0.75rem; color:#94a3b8; padding-top:6px;'>"
            f"{len(approval_email.split())} words</div>",
            unsafe_allow_html=True,
        )
    with c2:
        report = (
            f"AP/AR Processing Report\n{'='*40}\n\n"
            f"Vendor: {vendor}\nInvoice: {inv_number}\nTotal: {currency} {total_amt:,.2f}\nDue: {due_date}\n\n"
            f"Decision: {decision}\n{r.get('decision_reason','')}\n\n"
            f"PO Match: {match_status.upper()}\n"
            f"Duplicate Risk: {dup_risk.upper()}\n\n"
            f"Notification Email:\n{approval_email}"
        )
        st.download_button(
            "⬇️ Download report .txt",
            data=report,
            file_name="apar_report.txt",
            mime="text/plain",
            use_container_width=True,
        )