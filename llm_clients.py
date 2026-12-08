"""One place to create clients for every provider.
Gemini and Groq both speak the OpenAI API, so the same OpenAI library works for both."""
import os
from openai import OpenAI
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

PROVIDERS = {
    "gemini": {
        "key_env": "GEMINI_API_KEY",
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
        "model": "gemini-3.5-flash-lite",   # the model that works for you
    },
    "groq": {
        "key_env": "GROQ_API_KEY",
        "base_url": "https://api.groq.com/openai/v1",
        "model": "openai/gpt-oss-120b",
    },
}
MODEL = PROVIDERS["groq"]["model"]


def get_client(provider: str) -> OpenAI:
    cfg = PROVIDERS[provider]
    key = os.getenv(cfg["key_env"])
    if not key:
        raise ValueError(f"{cfg['key_env']} is missing from .env")
    return OpenAI(api_key=key, base_url=cfg["base_url"], timeout=60.0, max_retries=3)


def ask(provider: str, system_prompt: str, user_prompt: str, temperature: float = 0.7) -> str:
    """Send one system+user message to a provider and return the reply text."""
    client = get_client(provider)
    response = client.chat.completions.create(
        model=PROVIDERS[provider]["model"],
        temperature=temperature,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    )
    return response.choices[0].message.content

def get_model(type : str):
    provider = PROVIDERS[type]
    key = os.getenv(provider["key_env"])
    return ChatOpenAI(base_url=provider["base_url"] , model=provider["model"] , temperature= 0.3 , api_key= key)
