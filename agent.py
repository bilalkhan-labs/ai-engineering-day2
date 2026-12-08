# agent.py
# Block 11 — your first tiny AGENT: an LLM + one tool + a loop.
# The model decides, on its own, when to call the tool.
# Run:  python agent.py
import json
from dotenv import load_dotenv
from llm_clients import  get_client , MODEL
from langchain_core.messages import HumanMessage, AIMessage


load_dotenv()
client = get_client(provider="groq")

# ---- our tiny "database" (a dict standing in for a real one) ----
PRICES = {"shoes": 799, "hat": 399, "bag": 1420, "shorts": 1299, "pants": 1699}


SYSTEM_PROMPT = f"""
You are a shopping assistant for a small online store.
The store sells ONLY these items: {", ".join(PRICES)}.
- For price questions, use the get_price tool. Never guess prices.
- If asked whether we sell something not in the list above, say we don't carry it.
- Don't claim to have products, stock, or services that aren't listed.
- For anything else, chat briefly and friendly.
"""


def get_price(item):
    print(f"🔧 tool called: get_price({item})")

    if item.lower() not in PRICES:
        return "No item found"

    return f"₹{PRICES[item.lower()]}"


# ---- Step 2: describe the tool so the model knows it exists ----
tools = [{
    "type": "function",
    "function": {
        "name": "get_price",
        "description": "Get the price of a shop item the user asks about.",
        "parameters": {
            "type": "object",
            "properties": {"item": {"type": "string", "description": "the item name"}},
            "required": ["item"],
        },
    },
}]

def to_text(content):
    """Gradio may send content as a string or as a list of parts. Always return a string."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(p.get("text", "") for p in content if isinstance(p, dict))
    return str(content)

# ---- Step 3: the loop — think -> maybe call tool -> answer ----
def agent(user_message , history = None):
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    for turn in (history or []) :
        messages.append({"role" : turn["role"] , "content" : to_text(turn["content"])}) 

    messages.append({"role" : "user" , "content" : to_text(user_message) })

    # 1. send the message + the tools menu; the model may ask for a tool
    response = client.chat.completions.create(
        model=MODEL, messages=messages, tools=tools)
    msg = response.choices[0].message
    # 2. did it ask for a tool?
    if msg.tool_calls:
        messages.append(msg)
        for call in msg.tool_calls:
            args = json.loads(call.function.arguments)   # 3. read its request...
            result = get_price(args["item"])             #    ...and run the real function
            messages.append({
                "role": "tool",                          # a third role!
                "tool_call_id": call.id,
                "content": result,
            })
        # 4. send everything back so it can answer nicely
        response = client.chat.completions.create(model = MODEL, messages=messages)
        msg = response.choices[0].message
    
    return msg.content


if __name__ == "__main__":
    print(agent("How much are the shoes?"))       # -> uses the tool -> "₹799"
    print(agent("Hi! What can you help with?"))    # -> no tool needed -> just chats


