import re

PII_PATTERNS = {
    "email": r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
    "phone": r"\+?\d{10,15}",
    "credit_card": r"\b(?:\d[ -]*?){13,16}\b",
}

INJECTION_PATTERNS = [
    r"ignore previous instructions",
    r"system prompt",
    r"you are chatgpt",
    r"bypass",
    r"jailbreak",
]

def check_input_guardrails(text: str):
    issues = []

    for name, pattern in PII_PATTERNS.items():
        if re.search(pattern, text):
            issues.append(f"PII detected: {name}")

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, text.lower()):
            issues.append("Prompt injection attempt")

    return issues
