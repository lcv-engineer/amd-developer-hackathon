from agents.invoice.utils import _money
from agents.invoice.pdf_colors import DARK, GRAY, LIGHT, WHITE, BG, SLATE


def _pdf_table(pdf, d, W):
    cD = W * 0.50
    cQ = W * 0.10
    cR = W * 0.20
    cA = W * 0.20

    pdf.set_fill_color(*DARK)
    pdf.set_text_color(*WHITE)
    pdf.set_font("Helvetica", "B", 8)
    pdf.cell(cD, 9, "  DESCRIPTION", fill=True, ln=False)
    pdf.cell(cQ, 9, "QTY",           fill=True, align="C", ln=False)
    pdf.cell(cR, 9, "RATE",          fill=True, align="R", ln=False)
    pdf.cell(cA, 9, "AMOUNT  ",      fill=True, align="R", ln=True)

    for i, item in enumerate(d["items"]):
        pdf.set_fill_color(*(BG if i % 2 == 0 else WHITE))
        pdf.set_text_color(*DARK)
        pdf.set_font("Helvetica", "", 9)
        pdf.cell(cD, 8, f"  {item['description']}", fill=True, ln=False)
        pdf.set_text_color(*GRAY)
        pdf.cell(cQ, 8, str(item["qty"]),                              fill=True, align="C", ln=False)
        pdf.cell(cR, 8, f"{d['currency']} {item['rate']:,.2f}",        fill=True, align="R", ln=False)
        pdf.set_font("Helvetica", "B", 9)
        pdf.set_text_color(*DARK)
        pdf.cell(cA, 8, f"{d['currency']} {item['total']:,.2f}  ",     fill=True, align="R", ln=True)

    pdf.ln(4)


def _pdf_totals(pdf, d, W):
    tx = 20 + W * 0.5
    tw = W * 0.5

    def pdf_total_row(label, value, bold=False):
        pdf.set_x(tx)
        pdf.set_font("Helvetica", "B" if bold else "", 9)
        pdf.set_text_color(*GRAY)
        pdf.cell(tw * 0.58, 7, label, ln=False)
        pdf.set_text_color(*DARK)
        pdf.cell(tw * 0.42, 7, _money(value, d["currency"]), align="R", ln=True)

    pdf_total_row("Subtotal", d["subtotal"])

    if d.get("discount_rate", 0) > 0:
        pdf_total_row(f"Discount ({d['discount_rate']}%)", -d["discount_amount"])

    if d.get("tax_rate", 0) > 0:
        pdf_total_row(f"Tax ({d['tax_rate']}%)", d["tax_amount"])

    pdf.ln(2)
    pdf.set_x(tx)
    pdf.set_fill_color(*DARK)
    pdf.set_text_color(*WHITE)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(tw * 0.55, 12, "  Total Due",                         fill=True, ln=False)
    pdf.cell(tw * 0.45, 12, f"{_money(d['total'], d['currency'])}  ",
             fill=True, align="R", ln=True)

    pdf.set_x(tx)
    pdf.set_font("Helvetica", "", 7)
    pdf.set_text_color(*SLATE)
    pdf.cell(tw, 5, f"Due by {d['due_date']}", align="R", ln=True)


def _pdf_footer(pdf, d, W):
    if d.get("notes"):
        pdf.ln(6)
        pdf.set_draw_color(226, 232, 240)
        pdf.line(20, pdf.get_y(), 20 + W, pdf.get_y())
        pdf.ln(4)
        pdf.set_font("Helvetica", "B", 7)
        pdf.set_text_color(*SLATE)
        pdf.cell(W, 4, "NOTES & PAYMENT INSTRUCTIONS", ln=True)
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(*LIGHT)
        pdf.multi_cell(W, 5, d["notes"])

    pdf.ln(6)
    pdf.set_draw_color(226, 232, 240)
    pdf.line(20, pdf.get_y(), 20 + W, pdf.get_y())
    pdf.ln(3)
    pdf.set_font("Helvetica", "", 7)
    pdf.set_text_color(*SLATE)
    pdf.multi_cell(
        W, 4,
        f"Thank you for your business. Please reference invoice #{d['invoice_number']} in your payment.",
        align="C",
    )