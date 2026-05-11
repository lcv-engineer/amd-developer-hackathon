from routing.prompt_tree import ROUTING_DECISION_TREE
from routing.prompt_schemas import ROUTING_SCHEMAS

ROUTING_SYSTEM_PROMPT = (
    "You are a precision intent router for a business automation assistant.\n"
    "Your sole output must be a single valid JSON object — no explanation, no markdown, no code fences.\n\n"
    + ROUTING_DECISION_TREE
    + ROUTING_SCHEMAS
)