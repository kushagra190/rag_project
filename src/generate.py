from src.config import GROQ_API_KEY, GROQ_MODEL

PROMPT_TEMPLATE = """Answer the question using only the context below. If the answer is not in the context, say you don't know.

Context:
{context}

Question: {question}

Answer:"""


def build_prompt(question, chunks):
    context = "\n\n".join(c["text"] for c in chunks)
    return PROMPT_TEMPLATE.format(context=context, question=question)


def generate_answer(question, chunks):
    prompt = build_prompt(question, chunks)

    if not GROQ_API_KEY:
        return f"[GROQ_API_KEY not set, showing retrieved context only]\n\n{prompt}"

    try:
        from groq import Groq
        client = Groq(api_key=GROQ_API_KEY)
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"[Groq call failed, showing retrieved context only]\n\n{prompt}\n\n(Error: {e})"
