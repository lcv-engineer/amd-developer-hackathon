from agents.invoice.utils import _money


def build_invoice_txt(d: dict) -> str:
    cur = d["currency"]
    eq  = "=" * 74
    sep = "-" * 74

    def row(desc, qty_str, rate_str, amt_str):
        return f"  {desc:<40} {qty_str:>5}  {rate_str:>12}  {amt_str:>12}"

    def total_row(label, value):
        return f"  {label:<48}{_money(value, cur):>24}"

    lines = [
        eq,
        f"  INVOICE #{d['invoice_number']}",
        eq,
        f"  FROM : {d['your_name']}",
        f"         {d['your_email']}",
    ]
    if d.get("your_address"):
        lines.append(f"         {d['your_address']}")
    lines += [
        "",
        f"  TO   : {d['client_name']}",
        f"         {d['client_email']}",
    ]
    if d.get("client_address"):
        lines.append(f"         {d['client_address']}")
    lines += [
        "",
        f"  Issue Date : {d['issue_date']}",
        f"  Due Date   : {d['due_date']}",
        sep,
        row("DESCRIPTION", "QTY", "UNIT RATE", "AMOUNT"),
        sep,
    ]

    for it in d["items"]:
        qty_display = f"{it['qty']:.0f}" if it['qty'] == int(it['qty']) else f"{it['qty']:.2f}"
        lines.append(row(
            it['description'][:40],
            qty_display,
            _money(it['rate'], cur),
            _money(it['total'], cur),
        ))

    lines += [sep, total_row("Subtotal", d["subtotal"])]

    if d.get("discount_rate", 0) > 0:
        lines.append(total_row(f"Discount ({d['discount_rate']}%)", -d["discount_amount"]))

    if d.get("tax_rate", 0) > 0:
        lines.append(total_row(f"Tax ({d['tax_rate']}%)", d["tax_amount"]))

    lines += [
        eq,
        total_row("TOTAL DUE", d["total"]),
        eq,
    ]

    if d.get("notes"):
        lines += ["", "  NOTES", sep, f"  {d['notes']}", ""]

    lines.append(f"  Thank you for your business — please reference #{d['invoice_number']} in your payment.")

    return "\n".join(lines)