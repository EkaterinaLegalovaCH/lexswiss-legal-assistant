from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL
from prompts import get_sistem_prompt, build_user_prompt

groq_client = Groq(api_key=GROQ_API_KEY)

def generate_answer(question: str, context: str) -> str:
    system_prompt = get_sistem_prompt()
    user_prompt = build_user_prompt(question, context)

    chat_completion = groq_client.chat.completions.create(
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        model=GROQ_MODEL,
        temperature=0.1,
        max_tokens=900
    )
    return chat_completion.choices[0].message.content
