from agents.apar.results_top import render_decision_banner
from agents.apar.results_bottom import render_po_dup_email


def render_apar_results(r: dict):
    """Display full AP/AR results section."""
    render_decision_banner(r)
    render_po_dup_email(r)