import os
from openai import OpenAI, APIStatusError
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = OpenAI(
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    timeout=60.0,
    max_retries=5
)

try:
    response = client.chat.completions.create(
        model="gemini-3.5-flash-lite",
        messages=[
            {"role": "system", "content": "You are a funny joke teller."},
            {"role": "user", "content": "Tell me a joke."},
        ],
    )

    print(response.choices[0].message.content)

except APIStatusError as e:
    print("HTTP Status:", e.status_code)
    print("Server error details:", e.response.text)