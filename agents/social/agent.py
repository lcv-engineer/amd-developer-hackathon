import json

from core.ai import ask_ai
from core.agent_runner import Step, run_steps
from core.parsing import extract_json, first_line


ANALYSE_SYSTEM = (
    "You are a content strategist. Read the topic and reply with ONE line — no other text: "
    "CORE_MSG=<10-word max>; TONE=<professional|casual|inspirational|educational|promotional>; "
    "HOOK=<the single strongest angle to lead with, 8 words max>"
)

DRAFT_SYSTEM = (
    "You are a social media copywriter. Output ONLY a valid JSON object — no prose, no code fences:\n"
    "{\"linkedin\": \"<draft>\", \"x\": \"<draft>\", \"newsletter\": \"<draft>\"}\n\n"
    "Platform rules:\n"
    "linkedin: 150-300 words, professional narrative tone, end with a question or CTA, use line breaks\n"
    "x: max 280 chars, punchy opener, 1-2 relevant hashtags, no fluff\n"
    "newsletter: 80-120 words, warm conversational tone, clear subject line first as 'Subject: ...', "
    "one specific CTA at the end"
)

POLISH_SYSTEM = (
    "You are a senior content editor. Polish each of these three social media drafts. "
    "Return ONLY valid JSON with the same three keys — no prose, no code fences:\n"
    "{\"linkedin\": \"<polished>\", \"x\": \"<polished>\", \"newsletter\": \"<polished>\"}\n\n"
    "Rules: remove filler words, sharpen the hook, ensure platform character/word limits are respected, "
    "keep the author's voice. Do not add generic phrases like 'Excited to share' or 'Thrilled to announce'."
)


def run_social_agent(topic: str, goal: str, step_slot) -> dict:
    """3-step social media agent: Analyse → Draft 3 variants → Polish."""
    brief = f"Topic: {topic}\nGoal: {goal}"

    def analyse(prev):
        return first_line(ask_ai(brief, system=ANALYSE_SYSTEM), 220)

    def draft(prev):
        return extract_json(ask_ai(f"{brief}\nAnalysis: {prev[0]}", system=DRAFT_SYSTEM), {})

    def polish(prev):
        # Keep the unpolished drafts if the polish pass returns nothing usable.
        return extract_json(ask_ai(json.dumps(prev[1]), system=POLISH_SYSTEM), {}) or prev[1]

    meta, _drafts, posts = run_steps(
        step_slot, "Social media agent · live reasoning",
        [
            Step("Analyse topic and audience signals",
                 "Identifying core message, tone, and platform fit…",
                 analyse, lambda r: r or "Topic analysed."),
            Step("Draft LinkedIn, X, and Newsletter variants",
                 "Writing platform-specific drafts…",
                 draft, lambda r: "3 platform drafts ready — polishing now…"),
            Step("Polish all three for publish-ready output",
                 "Refining for clarity, hooks, and platform best practices…",
                 polish, lambda r: "All three posts ready."),
        ],
    )
    return {"meta": meta, "posts": posts}
