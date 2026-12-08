from llm_clients import ask
from scraper import fetch_website_contents

PERSONALITIES = {
    "Friendly": "You analyze the contents of a website and give a short, friendly summary. "
                "Ignore navigation menus. Respond in markdown.",
    "Snarky": "You analyze the contents of a website and give a short, snarky, humorous summary. "
              "Ignore navigation menus. Respond in markdown.",
    "Explain like I'm 10": "You analyze the contents of a website and explain it to a 10-year-old. "
                           "Ignore navigation menus. Respond in markdown.",
    "Hindi": "You analyze the contents of a website and give a short, friendly summary in Hindi. "
             "Ignore navigation menus. Respond in markdown.",
}


def summarize(url: str, personality: str = "Friendly", provider: str = "gemini") -> str:
    if not url or not url.strip():
        return "Please paste a URL first."
    website = fetch_website_contents(url)
    if website.startswith("Could not fetch"):
        return website
    try:
        return ask(provider, PERSONALITIES[personality], f"Summarize this website:\n\n{website}")
    except Exception as e:
        return f"The AI call failed: {e}"
