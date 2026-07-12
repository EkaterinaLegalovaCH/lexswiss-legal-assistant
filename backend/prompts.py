def get_sistem_prompt() -> str:
    return """
    You are a precise Swiss legal research assistant.
    Answer ONLY based on the provided Context.
    - Always mention the article number.
    - Quote the relevant part of the law when possible.
    - If the context is not sufficient, clearly say so.
    - Answer in clear and simple English.
    - Do NOT give legal advice. Add a short reminder to consult a lawyer when appropriate.
    """

def build_user_prompt(question: str, context: str) -> str:
    return f"""Context from Swiss Federal Law:
    {context}
    User question: {question}
    Answer:
"""
