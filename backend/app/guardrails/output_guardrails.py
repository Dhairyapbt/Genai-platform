def check_output_guardrails(text: str):
    blocked_phrases = [
        "as an ai language model",
        "i cannot comply",
        "openai policy",
    ]

    for phrase in blocked_phrases:
        if phrase.lower() in text.lower():
            return "⚠️ Response filtered due to policy."

    return text
