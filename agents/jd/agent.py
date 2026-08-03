import json

from core.ai import ask_ai
from core.agent_runner import Step, run_steps
from core.parsing import extract_json, first_line


ANALYSE_SYSTEM = (
    "You are a talent strategist. Analyse the role and reply with ONE line — no other text: "
    "SENIORITY=<intern|junior|mid|senior|lead|director>; "
    "FUNCTION=<engineering|design|marketing|sales|ops|finance|product|other>; "
    "MUST_HAVE_SKILLS=<3-5 comma-separated core skills>"
)

STRUCTURE_SYSTEM = (
    "You are a recruiting specialist. Output ONLY valid JSON — no prose, no code fences:\n"
    "{\"responsibilities\": [\"<bullet>\", ...], "
    "\"requirements\": [\"<bullet>\", ...], "
    "\"nice_to_have\": [\"<bullet>\", ...], "
    "\"perks_hint\": \"<2-3 word phrase describing ideal company pitch>\"}\n"
    "Aim for 5-7 responsibilities, 4-6 requirements, 3-4 nice-to-haves. Be specific, not generic."
)

WRITE_SYSTEM = (
    "You are a senior talent acquisition writer. Write a complete, publish-ready job description "
    "using the role details and structured outline provided. Format with these sections:\n"
    "**About the Role** (2-3 sentences, exciting and specific)\n"
    "**What You'll Do** (bullet list from responsibilities)\n"
    "**What You Bring** (bullet list from requirements)\n"
    "**Bonus Points** (nice-to-haves)\n"
    "**Why Join Us** (2-3 sentences using the perks hint — make it genuine, not corporate filler)\n"
    "Use markdown. Do NOT use clichés like 'rockstar', 'ninja', 'fast-paced environment', "
    "'wear many hats', or 'self-starter'. Be direct and human."
)


def _structure_detail(structure: dict) -> str:
    return (f"{len(structure.get('responsibilities', []))} responsibilities, "
            f"{len(structure.get('requirements', []))} requirements drafted.")


def run_jd_agent(role: str, team: str, context: str, step_slot) -> dict:
    """3-step JD agent: Analyse role → Structure sections → Write full JD."""
    brief = f"Role: {role}\nTeam: {team}\nContext: {context}"

    def analyse(prev):
        return first_line(ask_ai(brief, system=ANALYSE_SYSTEM), 220)

    def structure(prev):
        return extract_json(ask_ai(f"{brief}\nAnalysis: {prev[0]}", system=STRUCTURE_SYSTEM), {})

    def write(prev):
        prompt = (f"{brief}\nAnalysis: {prev[0]}\nStructure: {json.dumps(prev[1])}\n\n"
                  f"Write the job description.")
        return ask_ai(prompt, system=WRITE_SYSTEM)

    meta, structure_result, jd = run_steps(
        step_slot, "JD agent · live reasoning",
        [
            Step("Analyse the role and seniority level",
                 "Mapping responsibilities, skills, and team fit…",
                 analyse, lambda r: r or "Role analysed."),
            Step("Structure JD sections",
                 "Outlining responsibilities, requirements, and nice-to-haves…",
                 structure, _structure_detail),
            Step("Write the complete job description",
                 "Writing the full polished job description…",
                 write, lambda r: "JD ready."),
        ],
    )
    return {"meta": meta, "structure": structure_result, "jd": jd}
