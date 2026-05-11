from agents.invoice.utils import _money
from agents.invoice.html_parts import (
    _build_header_html, _build_rows_html, _build_totals_html, _build_notes_html,
)


def build_invoice_html(d: dict) -> str:
    cur         = d["currency"]
    header_html = _build_header_html(d, cur)
    rows_html   = _build_rows_html(d, cur)
    totals_html = _build_totals_html(d, cur)
    notes_html  = _build_notes_html(d)

    table_header = ("<table style='width:100%; border-collapse:collapse; margin-bottom:20px;'>"
        "<thead><tr style='background:#0f172a; color:white;'>"
        "<th style='padding:11px 16px; text-align:left; font-size:0.7rem; font-weight:600; border-radius:6px 0 0 0;'>DESCRIPTION</th>"
        "<th style='padding:11px 16px; text-align:center; font-size:0.7rem; font-weight:600; width:65px;'>QTY</th>"
        "<th style='padding:11px 16px; text-align:right; font-size:0.7rem; font-weight:600; width:120px;'>UNIT RATE</th>"
        "<th style='padding:11px 16px; text-align:right; font-size:0.7rem; font-weight:600; width:120px; border-radius:0 6px 0 0;'>AMOUNT</th>"
        f"</tr></thead><tbody>{rows_html}</tbody></table>")

    grand_total_box = (f"<div style='display:flex; justify-content:flex-end; margin-bottom:24px;'>"
        f"<div style='min-width:280px;'>{totals_html}"
        f"<div style='display:flex; justify-content:space-between; align-items:center; padding:13px 18px; background:#0f172a; border-radius:9px; margin-top:12px;'>"
        f"<div><div style='color:white; font-weight:700;'>Total Due</div><div style='color:#94a3b8; font-size:0.72rem;'>Due by {d['due_date']}</div></div>"
        f"<div style='color:#60a5fa; font-weight:800; font-size:1.2rem;'>{_money(d['total'], cur)}</div></div></div></div>")

    footer = f"<div style='border-top:1px solid F1F5F9_1; padding-top:14px; font-size:0.78rem; color:#94a3b8; text-align:center;'>Thank you for your business. Please reference invoice #{d['invoice_number']} in your payment.</div>"

    return (f"<div style='background:white; border:1px solid E2E8F0_1; border-radius:14px;"
            f"padding:44px 48px; font-family:Inter,sans-serif; max-width:780px;'>"
            f"{header_html}{table_header}{grand_total_box}{notes_html}{footer}</div>")