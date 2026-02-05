import os
from openai import OpenAI

def get_client():
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY not found. Did you forget to set it in your .env file?"
        )

    client = OpenAI(api_key=api_key)
    return client


def ask_chatbot(message: str) -> str:
    client = get_client()

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": message},
        ],
        temperature=0.7,
    )

    return response.choices[0].message.content
