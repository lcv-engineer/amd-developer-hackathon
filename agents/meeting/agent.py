import json

from core.ai import ask_ai
from core.agent_runner import Step, run_steps
from core.parsing import extract_json, first_line


PARSE_SYSTEM = (
    "You are a meeting analyst. Read the notes and reply with ONE line in this exact format — "
    "no other text: "
    "PARTICIPANTS=<comma-separated names or roles>; "
    "TOPICS=<2-4 word comma-separated list>; "
    "DECISIONS=<count of explicit decisions made>"
)

ACTION_SYSTEM = (
    "You are an action-item extractor. Output ONLY a valid JSON array — no prose, no code fences. "
    "Each element: {\"action\": \"<task>\", \"owner\": \"<name or role, or 'TBD'>\", \"deadline\": \"<date or 'TBD'>\"}. "
    "If no actions are mentioned, return []."
)

SUMMARY_SYSTEM = (
    "You are a professional meeting scribe. Given raw notes and extracted action items, "
    "write a clean meeting summary with three clearly labeled sections:\n"
    "1. **Key Discussion Points** — 3-5 bullets, one idea each\n"
    "2. **Decisions Made** — bullets for every concrete decision\n"
    "3. **Next Steps** — restate the action items in a table: | Action | Owner | Deadline |\n"
    "Use markdown. Be concise. No preamble or closing remarks."
)


def run_meeting_agent(raw_notes: str, step_slot) -> dict:
    """3-step meeting notes agent: Parse → Extract actions → Format summary."""

    def parse(prev):
        return first_line(ask_ai(raw_notes, system=PARSE_SYSTEM), 200)

    def extract_actions(prev):
        return extract_json(ask_ai(raw_notes, system=ACTION_SYSTEM), [])

    def summarise(prev):
        action_block = json.dumps(prev[1], indent=2) if prev[1] else "(none extracted)"
        prompt = (f"Raw notes:\n{raw_notes}\n\nExtracted actions:\n{action_block}\n\n"
                  f"Write the meeting summary.")
        return ask_ai(prompt, system=SUMMARY_SYSTEM)

    meta, actions, summary = run_steps(
        step_slot, "Meeting agent · live reasoning",
        [
            Step("Parse the meeting transcript",
                 "Identifying participants, topics, and key decisions…",
                 parse, lambda r: r or "Parsed."),
            Step("Extract action items",
                 "Scanning for tasks, owners, and deadlines…",
                 extract_actions, lambda r: f"{len(r)} action item(s) identified."),
            Step("Format shareable summary",
                 "Writing clean, shareable summary…",
                 summarise, lambda r: "Summary ready — review on the right."),
        ],
    )
    return {"meta": meta, "actions": actions, "summary": summary}
