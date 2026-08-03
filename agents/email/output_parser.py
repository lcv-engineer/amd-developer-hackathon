from core.parsing import extract_json


def parse_email_output(raw: str) -> dict:
    lines      = raw.strip().splitlines()
    analysis   = {}
    subject    = ""
    body_start = 0
    scan_from  = 0

    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("ANALYSIS:"):
            analysis = extract_json(stripped[9:], {})
            scan_from = i + 1
            break

    for i, line in enumerate(lines[scan_from:], start=scan_from):
        if line.strip().lower().startswith("subject:"):
            subject    = line.strip()[8:].strip()
            body_start = i + 1
            while body_start < len(lines) and not lines[body_start].strip():
                body_start += 1
            break

    if body_start == 0:
        body_start = scan_from

    body = "\n".join(lines[body_start:]).strip()
    return {"subject": subject, "body": body, "analysis": analysis}