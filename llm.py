# We send User query and retrieve information to the LLM and prepared a prompt for LLM in below code:-

from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()


def generate_answer(context, query):

    prompt = f"""
Answer the user's question using the provided context.

Context:
{context}

Question:
{query}
"""

    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response.choices[0].message.content

    return answer