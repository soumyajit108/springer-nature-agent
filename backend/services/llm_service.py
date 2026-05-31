from functools import lru_cache

from transformers import pipeline

from services.config import LLM_MODEL


@lru_cache(maxsize=1)
def get_generator():
    return pipeline("text-generation", model=LLM_MODEL)


def generate_answer(context: str, question: str) -> str:
    if not context.strip():
        return "No accessible paper text was found for the retrieved papers."

    prompt = f"""
You are an AI assistant that answers questions based on scientific papers.
Use only the provided context. If the context is insufficient, say so briefly.

Context:
{context}

Question:
{question}

Final Answer:
"""

    generator = get_generator()
    response = generator(prompt, max_new_tokens=300, do_sample=False)
    generated = response[0]["generated_text"]
    return generated.split("Final Answer:")[-1].strip()
