from agents.invoice.pdf_colors import DARK, BLUE, GRAY, LIGHT, BG, RED, SLATE, WHITE


def _pdf_header(pdf, d, W):
    pdf.set_font("Helvetica", "B", 20)
    pdf.set_text_color(*DARK)
    pdf.cell(W * 0.6, 10, d["your_name"] or "Your Business", ln=False)
    pdf.set_text_color(*BLUE)
    pdf.cell(W * 0.4, 10, "INVOICE", align="R", ln=True)

    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(*GRAY)
    pdf.cell(W * 0.6, 5, d["your_email"], ln=False)
    pdf.cell(W * 0.4, 5, f"# {d['invoice_number']}", align="R", ln=True)
    if d.get("your_address"):
        pdf.cell(W, 5, d["your_address"], ln=True)
    pdf.ln(5)


def _pdf_date_band(pdf, d, W):
    band_y = pdf.get_y()
    pdf.set_fill_color(241, 245, 249)
    pdf.rect(20, band_y, W, 14, "F")

    pdf.set_xy(24, band_y + 2)
    pdf.set_font("Helvetica", "", 7)
    pdf.set_text_color(*SLATE)
    pdf.cell(30, 4, "ISSUE DATE", ln=True)
    pdf.set_xy(24, pdf.get_y())
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*DARK)
    pdf.cell(50, 4, d["issue_date"])

    pdf.set_xy(85, band_y + 2)
    pdf.set_font("Helvetica", "", 7)
    pdf.set_text_color(*SLATE)
    pdf.cell(30, 4, "DUE DATE", ln=True)
    pdf.set_xy(85, pdf.get_y())
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*RED)
    pdf.cell(50, 4, d["due_date"])

    pdf.set_y(band_y + 18)


def _pdf_parties(pdf, d, W):
    box_y  = pdf.get_y()
    col_w  = (W - 6) / 2

    for col_x, label, name, email, addr in [
        (20,           "FROM",    d["your_name"],   d["your_email"],   d.get("your_address", "")),
        (20+col_w+6,   "BILL TO", d["client_name"], d["client_email"], d.get("client_address", "")),
    ]:
        pdf.set_fill_color(*BG)
        pdf.rect(col_x, box_y, col_w, 26, "F")

        pdf.set_xy(col_x + 4, box_y + 3)
        pdf.set_font("Helvetica", "", 7)
        pdf.set_text_color(*SLATE)
        pdf.cell(col_w - 8, 4, label, ln=True)

        pdf.set_xy(col_x + 4, pdf.get_y())
        pdf.set_font("Helvetica", "B", 9)
        pdf.set_text_color(*DARK)
        pdf.cell(col_w - 8, 5, name or "—", ln=True)

        pdf.set_xy(col_x + 4, pdf.get_y())
        pdf.set_font("Helvetica", "", 8)
        from agents.invoice.pdf_colors import LIGHT as _LIGHT
        pdf.set_text_color(*_LIGHT)
        pdf.cell(col_w - 8, 4, email, ln=True)

        if addr:
            pdf.set_xy(col_x + 4, pdf.get_y())
            pdf.cell(col_w - 8, 4, addr, ln=True)

    pdf.set_y(box_y + 30)