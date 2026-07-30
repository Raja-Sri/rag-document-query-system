import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

def generate_answer(query: str, context: str) -> str:
    prompt = f"""
You are a helpful AI tutor.

Rules:
- Use the context only for factual grounding
- Rewrite everything in your own words
- Explain clearly and simply
- Do NOT copy sentences from the context
- Do NOT sound like a research paper

Context (for reference):
{context}

Question:
{query}

Clear Answer:
"""
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.6,
        max_tokens=400
    )

    return response.choices[0].message.content.strip()