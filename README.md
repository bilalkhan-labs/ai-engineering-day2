# AI Engineering · Day 2: LangChain Chains, Memory & a Tool-Using Shop Agent

Day 2 of my AI Engineering journey. I rebuilt my Day 1 summarizer with **LangChain**, learned how chat **memory** really works, and built a **Smart Shop Assistant**: an AI agent that decides on its own when to call a tool. It runs on **free APIs** (Groq and Gemini), so no paid key is needed.

## What's inside

| File | What it shows |
|------|---------------|
| `scraper.py` | Helper from Day 1: turns a URL into readable page text |
| `summarizer_langchain.py` | The summarizer rebuilt as a LangChain chain: `prompt \| model \| parser` |
| `memory_demo.py` | Memory with the history typed by hand (the models only "remember" what you re-send) |
| `memory_chat.py` | A chat loop where the history builds itself after every turn |
| `agent.py` | The agent: system prompt + one tool (`get_price`) + a decision loop |
| `app.py` | Gradio chat UI around the agent, with conversation memory |
| `llm_clients.py` | One place that configures every provider (key, base URL, model) |

## How the agent works

```
user message ──► [system prompt + past turns + new message] ──► LLM
                                                                │
                                   asks for a tool? ──── no ───► reply
                                          │ yes
                                          ▼
                              run get_price(item) in Python
                                          │
                       send the result back to the LLM ──► reply
```

1. The tool is a normal Python function (`get_price`), described to the model as a JSON schema.
2. The model decides whether a question needs the tool. Nobody hardcodes that decision.
3. If it asks for the tool, the code runs it and sends the result back so the model can answer.
4. **Memory:** the model has no memory feature. Past turns from the chat are placed into the `messages` list on every call.

## Run it yourself

```bash
python -m venv .venv
.venv\Scripts\activate           # Windows (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env           # then paste your own keys into .env
python app.py                    # shop assistant UI (opens at http://127.0.0.1:7860)
```

Other entry points: `python agent.py`, `python memory_chat.py`, `python summarizer_langchain.py`.

### Free API keys

- **Groq:** https://console.groq.com
- **Gemini:** https://aistudio.google.com/apikey

Put them in `.env`:

```
GROQ_API_KEY=your_groq_key_here
GEMINI_API_KEY=your_gemini_key_here
```

> `.env` is in `.gitignore`. Never commit your keys.

## Things I learned (and bugs I fixed)

- Groq and Gemini expose OpenAI-compatible APIs, so the same client code works across providers by changing the key, base URL and model name.
- A system prompt is guidance, not a guarantee. When it didn't list what the store sells, the bot invented products. Giving the model the real catalog fixed it.
- `history` isn't an API parameter. If something isn't inside the `messages` list, the model never sees it.
- Gradio can deliver message `content` as a list of parts, which some APIs reject. I normalize it to plain text before sending.
- Keep the agent logic and the UI in separate files, with one job each.

## Tech stack

Python · LangChain · OpenAI-compatible SDK · Groq · Gemini · Gradio · python-dotenv · BeautifulSoup

## Next steps

- [ ] Add a second tool (`check_stock`) and let the agent choose between tools
- [ ] RAG: chat with my own documents
- [ ] Multi-agent workflows

---
