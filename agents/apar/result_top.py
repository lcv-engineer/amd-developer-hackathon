import streamlit as st
from agents.apar.agent import _APAR_MANUAL_MINUTES


def render_decision_banner(r: dict):
    """Render decision banner, time-saved tiles, and invoice summary."""
    decision  = r.get("decision", "APPROVE")
    elapsed   = r.get("_elapsed", 0)
    currency  = r.get("currency", "USD")
    total_amt = r.get("total_amount", 0)
    vendor    = r.get("vendor", "")
    inv_num   = r.get("inv_number", "")
    due_date  = r.get("due_date", "")
    line_items = r.get("line_items", [])

    dec_styles = {
        "APPROVE":  ("16A34A_1", "F0FDF4_1", "86EFAC_1", "✅ AUTO-APPROVED"),
        "ESCALATE": ("D97706_1", "FFFBEB_1", "FCD34D_1", "⚠️ ESCALATE TO MANAGER"),
        "HOLD":     ("DC2626_1", "FEF2F2_1", "FCA5A5_1", "🚫 ON HOLD — REVIEW REQUIRED"),
    }
    fg, bg, border, label = dec_styles.get(decision, dec_styles["ESCALATE"])
    st.markdown(
        f"<div style='background:{bg}; border:2px solid {border}; border-radius:10px; "
        f"padding:14px 20px; margin-bottom:16px;'>"
        f"<div style='font-size:0.8rem; font-weight:800; color:{fg}; "
        f"text-transform:uppercase; letter-spacing:0.08em;'>{label}</div>"
        f"<div style='font-size:0.88rem; color:#0f172a; margin-top:4px;'>"
        f"{r.get('decision_reason', '')}</div>"
        f"</div>",
        unsafe_allow_html=True,
    )

    saved_min = _APAR_MANUAL_MINUTES
    st.markdown(
        f"<div style='display:flex; gap:12px; margin-bottom:16px; flex-wrap:wrap;'>"
        f"<div style='background:#f0fdf4; border:1px solid 86EFAC_1; border-radius:8px; "
        f"padding:8px 14px; font-size:0.8rem;'>"
        f"<span style='color:#16a34a; font-weight:700;'>⏱️ Agent time: {elapsed:.1f}s</span></div>"
        f"<div style='background:#eff6ff; border:1px solid BFDBFE_1; border-radius:8px; "
        f"padding:8px 14px; font-size:0.8rem;'>"
        f"<span style='color:#1d4ed8; font-weight:700;'>👤 Manual time: ~{saved_min} min</span></div>"
        f"<div style='background:#fef9c3; border:1px solid FDE047_1; border-radius:8px; "
        f"padding:8px 14px; font-size:0.8rem;'>"
        f"<span style='color:#854d0e; font-weight:700;'>📈 Saved: ~{saved_min} min per invoice</span></div>"
        f"</div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        f"<div style='background:#f8fafc; border:1px solid E2E8F0_1; border-radius:9px; "
        f"padding:12px 16px; margin-bottom:12px; font-size:0.85rem;'>"
        f"<b>Vendor:</b> {vendor} &nbsp;·&nbsp; <b>Invoice:</b> {inv_num} &nbsp;·&nbsp; "
        f"<b>Total:</b> {currency} {total_amt:,.2f} &nbsp;·&nbsp; <b>Due:</b> {due_date}"
        f"</div>",
        unsafe_allow_html=True,
    )

    if line_items:
        with st.expander(f"📋 Line Items ({len(line_items)})", expanded=False):
            rows_html = (
                "<table style='width:100%; border-collapse:collapse; font-size:0.82rem;'>"
                "<thead><tr style='background:#f1f5f9;'>"
                "<th style='padding:7px 10px; text-align:left; color:#475569;'>Description</th>"
                "<th style='padding:7px 10px; text-align:right; color:#475569;'>Qty</th>"
                "<th style='padding:7px 10px; text-align:right; color:#475569;'>Unit Price</th>"
                "<th style='padding:7px 10px; text-align:right; color:#475569;'>Total</th>"
                "</tr></thead><tbody>"
            )
            for i, item in enumerate(line_items):
                bg_row = "F8FAFC_1" if i % 2 == 0 else "FFFFFF_1"
                rows_html += (
                    f"<tr style='background:{bg_row};'>"
                    f"<td style='padding:7px 10px; border-bottom:1px solid F1F5F9_1;'>{item.get('description','')}</td>"
                    f"<td style='padding:7px 10px; text-align:right; border-bottom:1px solid F1F5F9_1;'>{item.get('qty', 0)}</td>"
                    f"<td style='padding:7px 10px; text-align:right; border-bottom:1px solid F1F5F9_1;'>{currency} {float(item.get('unit_price',0)):,.2f}</td>"
                    f"<td style='padding:7px 10px; text-align:right; font-weight:600; border-bottom:1px solid F1F5F9_1;'>{currency} {float(item.get('total',0)):,.2f}</td>"
                    f"</tr>"
                )
            rows_html += "</tbody></table>"
            st.markdown(rows_html, unsafe_allow_html=True)