def grounded_prompt(context: str, question: str) -> str:
    return f"""
You are a reliable enterprise AI assistant.

Answer ONLY using the context below.
If the answer is not present, say:
"I do not have enough information."

Context:
{context}

Question:
{question}
"""
