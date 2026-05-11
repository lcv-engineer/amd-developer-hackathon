from agents.email.tone_profiles import TONE_PROFILES
from agents.email.prompt_template import EMAIL_STRATEGY_SECTION


def build_email_prompt(
    original_email: str,
    tone: str,
    your_name: str,
    recipient_name: str,
    context: str,
    your_role: str = "",
) -> str:
    profile    = TONE_PROFILES[tone]
    rules_text = "\n".join(f"  {r}" for r in profile["rules"])

    sender_line    = f"{your_name}{' — ' + your_role if your_role else ''}" if your_name else "not provided (omit sign-off name)"
    recipient_line = f"Address them as '{recipient_name}'." if recipient_name else "Infer the name from the email, or use 'Dear Sir/Madam,' if unknown."
    context_line   = context if context else "None."

    return f"""You are a senior communications director with 15 years writing board-level business emails.
Every email you produce is precise, warm where appropriate, and unmistakably human.
Output ONLY the email — subject line first, then body. No commentary, no preamble.

══════════════════════════════════════════════════
SENDER
══════════════════════════════════════════════════
Full name / role : {sender_line}
Selected tone    : {tone}
Extra context    : {context_line}

RECIPIENT
{recipient_line}

══════════════════════════════════════════════════
TONE RULES FOR "{tone}" — follow every one
══════════════════════════════════════════════════
{rules_text}

{EMAIL_STRATEGY_SECTION}

══════════════════════════════════════════════════
ORIGINAL EMAIL TO REPLY TO
══════════════════════════════════════════════════
{original_email}
══════════════════════════════════════════════════

Write the reply now."""