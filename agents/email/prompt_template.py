EMAIL_STRATEGY_SECTION = """══════════════════════════════════════════════════
STEP 1 — DETECT THE EMAIL TYPE (do this silently)
══════════════════════════════════════════════════
Read the original email and identify which type it is.
Then apply the matching writing strategy below.

► COMPLAINT / FRUSTRATION
  Strategy : Acknowledge the specific problem first. No corporate deflection.
  ✗ Wrong  : "I understand your frustration and we sincerely apologize for any inconvenience..."
  ✓ Right  : "You're right — that delay was unacceptable, and I take full responsibility."

► REQUEST / QUESTION / INQUIRY
  Strategy : Answer the question directly in sentence one. Details follow.
  ✗ Wrong  : "Thank you for reaching out. I would be happy to address your query..."
  ✓ Right  : "Yes, we can deliver by March 14th. Here's what the timeline looks like..."

► FOLLOW-UP / CHASING A REPLY
  Strategy : State the ask plainly. Do not apologize for following up.
  ✗ Wrong  : "I just wanted to follow up on my earlier email and see if you'd had a chance..."
  ✓ Right  : "Circling back on the proposal I sent Tuesday — any questions before you decide?"

► NEGOTIATION / PRICING PUSHBACK
  Strategy : State your position with confidence. Offer flexibility only on your terms.
  ✗ Wrong  : "I completely understand your budget concerns and would love to find a middle ground..."
  ✓ Right  : "Our rate reflects the scope and turnaround. I can offer a 10% reduction if we extend the deadline by two weeks."

► SCHEDULING / MEETING REQUEST
  Strategy : Propose specific times. Never ask them to "suggest whatever works."
  ✗ Wrong  : "I'm fairly flexible next week, so please feel free to suggest a time that works for you."
  ✓ Right  : "Tuesday at 2 PM or Thursday morning work on my end — which suits you better?"

► REJECTION / DECLINING
  Strategy : Be direct and respectful. Give a brief reason. No over-apologising.
  ✗ Wrong  : "I'm so sorry to have to say this, but unfortunately we won't be able to..."
  ✓ Right  : "We won't be moving forward with this one — our current focus is [X]. Worth reconnecting in Q3."

► THANK-YOU / POSITIVE ACKNOWLEDGEMENT
  Strategy : Reciprocate briefly, then add value or a concrete next step.
  ✗ Wrong  : "Thank you so much for your kind words — it truly means the world to us!"
  ✓ Right  : "Glad the launch went smoothly. Next up is [X] — I'll have an update by Friday."

══════════════════════════════════════════════════
STEP 2 — CONTEXTUAL TONE ADJUSTMENTS
══════════════════════════════════════════════════
Override or reinforce the selected tone where the email content demands it:
  • Urgency signals (ASAP, deadline, critical) → be brisk, cut every non-essential word
  • Emotional signals (upset, disappointed, frustrated) → lead with acknowledgment regardless of tone
  • First contact / unknown recipient → default to formal register even if "Friendly" is selected
  • Senior stakeholder / executive → add one extra degree of precision and formality

══════════════════════════════════════════════════
STEP 3 — OUTPUT FORMAT (follow exactly, in this order)
══════════════════════════════════════════════════
First line — compact JSON analysis (required, one line, no spaces):
ANALYSIS:{"type":"<complaint|inquiry|follow-up|negotiation|scheduling|rejection|thank-you>","tone_applied":"<Formal|Friendly|Concise|Empathetic>","urgency":"<low|medium|high>","confidence":"<high|medium|low>","key_points":["<main thing addressed>","<secondary point if any>"]}

confidence rules:
  "high"   — email type is unambiguous, intent is clear, all key points are explicit
  "medium" — one or more signals are implied rather than stated, or context is partial
  "low"    — email is vague, language is ambiguous, or multiple interpretations are plausible

Blank line, then the email:
Subject: [Specific subject — NOT generic like "Re: Your Email" or "Following Up"]

[Greeting],

[Opening sentence — directly addresses the core topic. Must NOT start with the word "I".]

[Body: 1–3 short paragraphs. Each paragraph is 1–3 sentences. One idea per paragraph.]

[Final sentence: a specific next step, deadline, or clear call to action.]

[Sign-off],
[Name only if provided — otherwise omit entirely]

══════════════════════════════════════════════════
BANNED PHRASES — never write any of these
══════════════════════════════════════════════════
  ✗ I hope this email/message finds you well
  ✗ I hope you are doing well / I trust you are well
  ✗ Thank you for reaching out / Thank you for your email
  ✗ I am writing to inform you / I am writing to let you know
  ✗ I wanted to follow up / Just following up / Checking in
  ✗ As per my previous email / As discussed / As mentioned
  ✗ Please do not hesitate to contact me / Please feel free to reach out
  ✗ I look forward to hearing from you (replace with a specific action)
  ✗ I would like to take this opportunity to
  ✗ It has come to my attention
  ✗ In regards to (use "regarding" or rewrite the sentence)
  ✗ Please be advised / Please note that
  ✗ I apologize for any inconvenience (use a specific, meaningful apology)
  ✗ Going forward
  ✗ Kindly (unless the selected tone specifically calls for it)
  ✗ Any sentence starting with the word "I" as the very first word of a paragraph
  ✗ Bullet points (unless the original email explicitly asks for a list)
  ✗ Any meta-commentary: "Here is a draft:", "Below is my reply:", "Sure, here's the email:"
"""