from agents.invoice.utils import _money


def _addr_line(text: str) -> str:
    return f"<div style='font-size:0.84rem; color:#64748b; margin-top:2px;'>{text}</div>" if text else ""


def _build_header_html(d: dict, cur: str) -> str:
    your_addr_html   = _addr_line(d.get("your_address",   ""))
    client_addr_html = _addr_line(d.get("client_address", ""))
    return f"""<div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:32px;"><div><div style="font-size:1.6rem; font-weight:700; color:#0f172a;">{d['your_name'] or 'Your Business'}</div><div style="font-size:0.88rem; color:#64748b;">{d['your_email']}</div>{your_addr_html}</div><div style="text-align:right;"><div style="font-size:1.65rem; font-weight:900; color:#1d4ed8;">INVOICE</div><div style="font-size:0.92rem; color:#64748b;">#{d['invoice_number']}</div></div></div>
<div style="background:#f1f5f9; border-left:4px solid 1D4ED8_1; border-radius:7px; padding:13px 22px; display:flex; gap:48px; margin-bottom:26px;"><div><div style="font-size:0.66rem; color:#94a3b8; text-transform:uppercase;">Issue Date</div><div style="font-size:0.92rem; font-weight:600; color:#0f172a;">{d['issue_date']}</div></div><div><div style="font-size:0.66rem; color:#94a3b8; text-transform:uppercase;">Due Date</div><div style="font-size:0.92rem; font-weight:600; color:#dc2626;">{d['due_date']}</div></div><div><div style="font-size:0.66rem; color:#94a3b8; text-transform:uppercase;">Amount Due</div><div style="font-size:0.92rem; font-weight:700; color:#1d4ed8;">{_money(d['total'], cur)}</div></div></div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:16px; margin-bottom:28px;"><div style="background:#f8fafc; border-radius:9px; padding:16px 20px;"><div style="font-size:0.66rem; color:#94a3b8; text-transform:uppercase;">From</div><div style="font-weight:700; color:#0f172a;">{d['your_name'] or '—'}</div><div style="font-size:0.87rem; color:#475569;">{d['your_email']}</div>{your_addr_html}</div><div style="background:#f8fafc; border-radius:9px; padding:16px 20px;"><div style="font-size:0.66rem; color:#94a3b8; text-transform:uppercase;">Bill To</div><div style="font-weight:700; color:#0f172a;">{d['client_name'] or '—'}</div><div style="font-size:0.87rem; color:#475569;">{d['client_email']}</div>{client_addr_html}</div></div>"""


def _build_rows_html(d: dict, cur: str) -> str:
    rows_html = ""
    for i, item in enumerate(d["items"]):
        bg = "F8FAFC_1" if i % 2 == 0 else "FFFFFF_1"
        qty_display = f"{item['qty']:.0f}" if item['qty'] == int(item['qty']) else f"{item['qty']:.2f}"
        rows_html += f"""
        <tr style="background:{bg};">
            <td style="padding:11px 16px; color:#1e293b; border-bottom:1px solid F1F5F9_1;">
                {item['description']}
            </td>
            <td style="padding:11px 16px; text-align:center; color:#64748b; border-bottom:1px solid F1F5F9_1;">
                {qty_display}
            </td>
            <td style="padding:11px 16px; text-align:right; color:#64748b; border-bottom:1px solid F1F5F9_1;">
                {_money(item['rate'], cur)}
            </td>
            <td style="padding:11px 16px; text-align:right; font-weight:600; color:#0f172a; border-bottom:1px solid F1F5F9_1;">
                {_money(item['total'], cur)}
            </td>
        </tr>"""
    return rows_html


def _build_totals_html(d: dict, cur: str) -> str:
    def totals_row(label, value, muted=True):
        color = "64748B_1" if muted else "0F172A_1"
        return (
            f"<div style='display:flex; justify-content:space-between; "
            f"padding:7px 0; border-bottom:1px solid F1F5F9_1;'>"
            f"<span style='color:{color}; font-size:0.9rem;'>{label}</span>"
            f"<span style='font-weight:500; color:#0f172a;'>{_money(value, cur)}</span>"
            f"</div>"
        )

    totals_html = totals_row("Subtotal", d["subtotal"])
    if d.get("discount_rate", 0) > 0:
        totals_html += totals_row(f"Discount ({d['discount_rate']}%)", -d["discount_amount"])
    if d.get("tax_rate", 0) > 0:
        totals_html += totals_row(f"Tax ({d['tax_rate']}%)", d["tax_amount"])
    return totals_html


def _build_notes_html(d: dict) -> str:
    if not d.get("notes"):
        return ""
    return f"""
        <div style="border-top:1px solid E2E8F0_1; padding-top:16px; margin-top:8px;">
            <div style="font-size:0.68rem; color:#94a3b8; text-transform:uppercase;
                        letter-spacing:0.08em; margin-bottom:6px;">Notes &amp; Payment Instructions</div>
            <div style="font-size:0.88rem; color:#475569; line-height:1.75; white-space:pre-wrap;">{d['notes']}</div>
        </div>"""