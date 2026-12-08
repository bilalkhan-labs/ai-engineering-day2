"""Mini LLM Arena: one prompt, two models side by side, vote for the better answer."""
import gradio as gr
from llm_clients import ask, PROVIDERS

SYSTEM = "You are a helpful assistant. Keep answers concise."
votes = {"gemini": 0, "groq": 0}


def scoreboard() -> str:
    return (f"**Scoreboard** — Gemini ({PROVIDERS['gemini']['model']}): {votes['gemini']}  |  "
            f"Groq ({PROVIDERS['groq']['model']}): {votes['groq']}")


def compare(prompt: str):
    if not prompt.strip():
        return "Type a prompt first.", "Type a prompt first."
    outs = []
    for p in ("gemini", "groq"):
        try:
            outs.append(ask(p, SYSTEM, prompt))
        except Exception as e:
            outs.append(f"Error: {e}")
    return outs[0], outs[1]


def vote(provider: str):
    votes[provider] += 1
    return scoreboard()


with gr.Blocks(title="Mini LLM Arena") as demo:
    gr.Markdown("# 🥊 Mini LLM Arena\nOne prompt, two models. Vote for the better answer.")
    prompt = gr.Textbox(label="Your prompt", placeholder="Explain recursion to an Android developer")
    go = gr.Button("Fight!", variant="primary")
    with gr.Row():
        with gr.Column():
            gr.Markdown("### Model A: Gemini")
            out_a = gr.Markdown()
            btn_a = gr.Button("👍 A is better")
        with gr.Column():
            gr.Markdown("### Model B: Llama (Groq)")
            out_b = gr.Markdown()
            btn_b = gr.Button("👍 B is better")
    board = gr.Markdown(scoreboard())

    go.click(compare, prompt, [out_a, out_b])
    btn_a.click(lambda: vote("gemini"), None, board)
    btn_b.click(lambda: vote("groq"), None, board)

if __name__ == "__main__":
    demo.launch()
