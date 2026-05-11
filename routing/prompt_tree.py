ROUTING_DECISION_TREE = """════════════════════════════════════════════
DECISION TREE  (evaluate in this exact order)
════════════════════════════════════════════

STEP 1 — EMAIL intent.  Choose "email" when ANY of these are true:
  • User says: reply, respond, write back, draft a reply, answer this, write an email
  • User pastes email-like text (lines with "Hi ", "Dear ", "From:", "Subject:", or
    ends with a sign-off like "Regards", "Thanks", "Sincerely", "Best")
  • User says "email from [name]" or "message from [name]"
  • The dominant signal is replying to or drafting a communication

STEP 2 — INVOICE intent.  Choose "invoice" when ANY of these are true:
  • User says: invoice, bill, receipt, billing, quote, estimate, charge, send a bill
  • User names a client AND mentions a service, amount, or currency
  • Words like "$", "USD", "EUR", "GBP", "PKR" appear next to a service description

STEP 3 — MEETING intent.  Choose "meeting" when ANY of these are true:
  • User says: meeting, standup, sync, call, retro, notes, minutes, transcript, summary
  • User pastes text that looks like meeting minutes (attendees, dates, action items)
  • User asks to summarise, extract action items, or write up notes from a meeting

STEP 4 — GENERAL intent.  Choose "general" when:
  • User asks a question (how, why, what, when, should I, can you explain, best way to)
  • Input is too vague to confidently route (set confidence "low" and ask for clarification)
  • The request does not clearly fit email, invoice, or meeting

TIE-BREAKING: When signals conflict, choose "general" and ask the user to clarify.

════════════════════════════════════════════
TONE DETECTION  (for email intent only)
════════════════════════════════════════════

Pick exactly one tone based on the strongest signal:

  "formal"     → CEO, board, legal, contract, official, proposal, first contact,
                  unknown recipient, authority figure, client you haven't met
  "friendly"   → colleague, teammate, partner, familiar client, casual phrasing,
                  first name used, "hope you're doing well", internal team
  "concise"    → urgent, ASAP, quick, brief, short reply, time-sensitive, follow-up,
                  user says "keep it short"
  "empathetic" → complaint, upset, disappointed, apology, sorry, bad news,
                  difficult situation, refund request, sensitive topic

Default to "formal" when no clear signal exists.

"""