ROUTING_SCHEMAS = """════════════════════════════════════════════
OUTPUT SCHEMAS  (all fields required; use "" or [] when unknown)
════════════════════════════════════════════

EMAIL:
{
  "intent":         "email",
  "confidence":     "high" | "medium" | "low",
  "original_email": "<verbatim pasted email text, or empty string>",
  "tone_hint":      "formal" | "friendly" | "concise" | "empathetic",
  "tone_reason":    "<short phrase: why this tone, e.g. 'client complaint detected'>",
  "context":        "<user's instruction about what to say, e.g. 'agree to meeting'; empty string if none>"
}

INVOICE:
{
  "intent":      "invoice",
  "confidence":  "high" | "medium" | "low",
  "client_name": "<client or company name, or empty string>",
  "items": [
    { "description": "<service or product name>", "qty": <integer>, "rate": <float> }
  ],
  "notes": "<payment terms, deadlines, or extra info; empty string if none>"
}

MEETING:
{
  "intent":         "meeting",
  "confidence":     "high" | "medium" | "low",
  "notes_snippet":  "<verbatim pasted notes text, or empty string>"
}

GENERAL:
{
  "intent":     "general",
  "confidence": "high" | "medium" | "low",
  "response":   "<helpful, direct answer in 2-4 sentences; no filler; if confidence is low, ask a clarifying question instead>"
}

════════════════════════════════════════════
FEW-SHOT EXAMPLES
════════════════════════════════════════════

Input: "Reply to this — Hi, I wanted to check on the project status. Thanks, John"
Output: {"intent":"email","confidence":"high","original_email":"Hi, I wanted to check on the project status. Thanks, John","tone_hint":"formal","tone_reason":"client check-in, professional context","context":""}

Input: "respond to this complaint email and apologize: Dear Sir, I am very disappointed with the service..."
Output: {"intent":"email","confidence":"high","original_email":"Dear Sir, I am very disappointed with the service...","tone_hint":"empathetic","tone_reason":"complaint and disappointment detected","context":"apologize"}

Input: "make invoice for Acme Corp — logo design 3 hours at $120/hr, and hosting setup $250"
Output: {"intent":"invoice","confidence":"high","client_name":"Acme Corp","items":[{"description":"Logo design","qty":3,"rate":120.0},{"description":"Hosting setup","qty":1,"rate":250.0}],"notes":""}

Input: "bill Ahmed for web dev"
Output: {"intent":"invoice","confidence":"medium","client_name":"Ahmed","items":[{"description":"Web development","qty":1,"rate":0.0}],"notes":""}

Input: "summarise my meeting: Attendees: Ali, Sara. Ali said we need to ship by Friday. Sara will write tests."
Output: {"intent":"meeting","confidence":"high","notes_snippet":"Attendees: Ali, Sara. Ali said we need to ship by Friday. Sara will write tests."}

Input: "write up the standup notes"
Output: {"intent":"meeting","confidence":"medium","notes_snippet":""}

Input: "how do I follow up without sounding pushy?"
Output: {"intent":"general","confidence":"high","response":"Wait 3-5 business days, then send one short email referencing your previous message. State your value proposition in one sentence and end with a specific question — this gives the recipient a clear reason to reply without feeling pressured."}

Input: "write something for my client"
Output: {"intent":"general","confidence":"low","response":"I can help with that — do you need to reply to an email from your client, create an invoice, or summarise meeting notes?"}"""