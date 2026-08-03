"""
Run every agent against the configured endpoint, without Streamlit.

The point is prompt compliance: Mistral 7B follows "output ONLY valid JSON"
less reliably than GPT-4o Mini, and until the provider-routing bug was fixed
no request had ever actually reached the open-source path from the UI. This
script exercises the real prompts against the real endpoint so failures show
up in one run instead of nine pages of clicking.

Usage (from the repo root, with .streamlit/secrets.toml filled in):

    python scripts/smoke_endpoint.py
    python scripts/smoke_endpoint.py --only meeting,contract
    python scripts/smoke_endpoint.py --verbose      # dump raw model replies

Exit code is non-zero if any agent errored or returned empty structured output.
"""

import argparse
import pathlib
import sys
import time
import tomllib
from contextlib import contextmanager

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from openai import OpenAI  # noqa: E402

SECRETS = pathlib.Path(__file__).resolve().parent.parent / ".streamlit" / "secrets.toml"
MODEL = "mistralai/Mistral-7B-Instruct-v0.2"


class FakeSlot:
    """Stands in for the Streamlit placeholder each agent paints into."""

    @contextmanager
    def container(self):
        yield


def resolve_endpoint():
    """Mirror the priority in core/providers/hf.py: AMD vLLM, then HF, then OpenAI."""
    if not SECRETS.exists():
        sys.exit(f"No {SECRETS} — copy secrets.toml.example and fill it in.")
    cfg = tomllib.loads(SECRETS.read_text(encoding="utf-8"))

    amd = (cfg.get("AMD_VLLM_URL") or "").strip()
    hf = (cfg.get("HF_API_KEY") or "").strip()
    openai_key = (cfg.get("OPENAI_API_KEY") or "").strip()

    if amd:
        return amd.rstrip("/"), "not-needed", MODEL, "AMD MI300X (vLLM)"
    if hf:
        return (
            "https://api-inference.huggingface.co/models/" + MODEL + "/v1",
            hf, MODEL, "Hugging Face",
        )
    if openai_key:
        return None, openai_key, "gpt-4o-mini", "OpenAI (fallback)"
    sys.exit("No endpoint configured in .streamlit/secrets.toml.")


def build_ask(base_url, api_key, model, verbose):
    client = OpenAI(base_url=base_url, api_key=api_key) if base_url else OpenAI(api_key=api_key)

    def ask(prompt, system=""):
        response = client.chat.completions.create(
            model=model,
            max_tokens=1024,
            messages=[
                {"role": "system", "content": system or "You are a helpful business assistant."},
                {"role": "user", "content": prompt},
            ],
        )
        text = response.choices[0].message.content or ""
        if verbose:
            print(f"\n    ── system: {system[:80]}…\n    ── reply : {text[:300]}\n")
        return text

    return ask


# Each case: name -> (callable(slot), checks(result) -> list of complaint strings)
def build_cases(slot):
    import agents.contract.agent as contract
    import agents.email.agent as email
    import agents.invoice.agent as invoice
    import agents.jd.agent as jd
    import agents.meeting.agent as meeting
    import agents.social.agent as social
    import agents.support.agent as support
    import agents.apar.agent as apar

    notes = ("Standup 3 Mar. Vi, Alex, Mai. Decided to ship v2 on Friday. "
             "Alex to fix the login bug by Wednesday. Mai will draft release notes.")
    contract_text = ("SERVICE AGREEMENT between Acme Ltd and Beta Co. Term: 24 months, "
                     "auto-renewing. Fees: $5,000/month, net 60. Either party may terminate "
                     "with 90 days notice. Liability capped at fees paid in the prior month.")
    invoice_text = ("INVOICE INV-2024-881 from Globex Supplies. Date 2024-03-02. "
                    "Due 2024-04-01. 10 x widget @ 25.00. 4 x gasket @ 12.50. Total 300.00 USD.")

    return {
        "email": (
            lambda: email.run_email_agent(
                "Our shipment is two weeks late and nobody has replied to my last email.",
                "Formal", "Vi", "Alex", "shipping delay on order 8812", "Support Lead", slot),
            lambda r: [] if isinstance(r, str) and r.strip() else ["empty reply"],
        ),
        "invoice": (
            lambda: invoice.run_invoice_agent(
                "12 hours of design work at $85/hour and a flat $400 brand audit", "USD", slot),
            lambda r: [] if r else ["no line items parsed (model did not return a JSON array)"],
        ),
        "meeting": (
            lambda: meeting.run_meeting_agent(notes, slot),
            lambda r: ([] if r["actions"] else ["actions[] empty — JSON array not returned"])
                      + ([] if r["meta"] else ["meta line empty"])
                      + ([] if r["summary"].strip() else ["summary empty"]),
        ),
        "contract": (
            lambda: contract.run_contract_agent(contract_text, slot),
            lambda r: ([] if r["risks"] else ["risks[] empty — JSON array not returned"])
                      + ([] if r["summary"].strip() else ["summary empty"]),
        ),
        "social": (
            lambda: social.run_social_agent("our AP/AR agent launch", "drive signups", slot),
            lambda r: [k for k in ("linkedin", "x", "newsletter")
                       if not (r["posts"].get(k) or "").strip()] or [],
        ),
        "jd": (
            lambda: jd.run_jd_agent("Backend Engineer", "Platform", "remote, Series A", slot),
            lambda r: ([] if r["structure"].get("responsibilities") else ["structure JSON empty"])
                      + ([] if r["jd"].strip() else ["JD text empty"]),
        ),
        "support": (
            lambda: support.run_support_agent(
                "I was charged twice this month and support has not replied.", "OpsCopilot", slot),
            lambda r: [] if r["reply"].strip() else ["reply empty"],
        ),
        "apar": (
            lambda: apar.run_apar_agent(invoice_text, "PO-4471: 10 widget @ 25.00, 4 gasket @ 12.50",
                                        "INV-2024-702 Globex 250.00 paid 2024-02-01", 1000.0, slot),
            lambda r: ([] if r["vendor"] != "Unknown Vendor" else ["invoice extraction failed"])
                      + ([] if r["decision"] else ["no routing decision"]),
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", help="comma-separated agent names")
    parser.add_argument("--verbose", action="store_true", help="print raw model replies")
    args = parser.parse_args()

    base_url, api_key, model, source = resolve_endpoint()
    print(f"Endpoint : {source}")
    print(f"Model    : {model}")
    print(f"Base URL : {base_url or 'https://api.openai.com/v1 (default)'}\n")

    ask = build_ask(base_url, api_key, model, args.verbose)

    # Every agent imported ask_ai by name, so patch each module that holds one.
    import core.agent_runner as runner
    import agents.apar.agent as apar_agent
    import agents.apar.step_ab as apar_ab
    import agents.apar.step_cd as apar_cd
    import agents.contract.agent as contract
    import agents.email.agent as email
    import agents.invoice.parser as invoice_parser
    import agents.jd.agent as jd
    import agents.meeting.agent as meeting
    import agents.social.agent as social
    import agents.support.agent as support

    for module in (email, invoice_parser, meeting, contract, social, jd, support,
                   apar_ab, apar_cd):
        module.ask_ai = ask
    for module in (runner, apar_agent, apar_ab, apar_cd):
        module.render_agent_steps = lambda state, title="": None

    cases = build_cases(FakeSlot())
    wanted = args.only.split(",") if args.only else list(cases)

    failures = 0
    for name in wanted:
        if name not in cases:
            print(f"  ??   {name:9s} unknown agent")
            continue
        run, check = cases[name]
        started = time.perf_counter()
        try:
            result = run()
        except Exception as exc:
            failures += 1
            print(f"  FAIL {name:9s} {time.perf_counter() - started:5.1f}s  "
                  f"{type(exc).__name__}: {exc}")
            continue

        elapsed = time.perf_counter() - started
        complaints = check(result)
        if complaints:
            failures += 1
            print(f"  WARN {name:9s} {elapsed:5.1f}s  {'; '.join(complaints)}")
        else:
            print(f"  OK   {name:9s} {elapsed:5.1f}s")

    print()
    if failures:
        print(f"{failures} agent(s) need attention. Re-run with --verbose to see raw replies.")
    else:
        print("All agents produced usable output on this endpoint.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
