def _money(amount: float, currency: str) -> str:
    """Format a monetary amount: 'USD 1,250.00'"""
    return f"{currency} {amount:,.2f}"