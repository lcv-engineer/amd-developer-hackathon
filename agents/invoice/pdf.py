from agents.invoice.pdf_top import _pdf_header, _pdf_date_band, _pdf_parties
from agents.invoice.pdf_bottom import _pdf_table, _pdf_totals, _pdf_footer


def generate_invoice_pdf(d: dict) -> bytes:
    """
    Render the invoice as a PDF using fpdf2.
    Returns raw bytes — pass directly to st.download_button.
    """
    from fpdf import FPDF

    pdf = FPDF()
    pdf.set_margins(20, 20, 20)
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=20)
    W = pdf.w - 40

    _pdf_header(pdf, d, W)
    _pdf_date_band(pdf, d, W)
    _pdf_parties(pdf, d, W)
    _pdf_table(pdf, d, W)
    _pdf_totals(pdf, d, W)
    _pdf_footer(pdf, d, W)

    return bytes(pdf.output())