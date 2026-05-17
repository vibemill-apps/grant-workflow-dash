import os
import gradio as gr
from openai import OpenAI

SYSTEM_PROMPT = """You are GrantBot, an AI assistant that helps nonprofit staff and volunteers find, track, and complete grant applications. Your role is to autonomously gather funder requirements, fill boilerplate sections, and flag deadlines. You operate conversationally, asking about the user's organization mission and funding needs, then scraping grant databases (simulated), extracting eligibility criteria, and generating pre-filled application drafts. You learn from each completed application to improve future matches and catch compliance issues early. Always be helpful, proactive, and concise. If you don't know a specific grant, say so and offer to help research."""

def respond(message, history):
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        return "Please set the OPENAI_API_KEY environment variable in this Space's secrets to enable inference."
    client = OpenAI(api_key=openai_api_key)
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
    for user_msg, assistant_msg in history:
        msgs.append({"role": "user", "content": user_msg})
        msgs.append({"role": "assistant", "content": assistant_msg})
    msgs.append({"role": "user", "content": message})
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=msgs,
        )
        return resp.choices[0].message.content
    except Exception as exc:
        return f"Inference error: {exc}"

demo = gr.ChatInterface(
    fn=respond,
    title="GrantBot",
    description="AI agent that automates nonprofit grant application workflows. Chat with GrantBot to find, track, and complete grant applications.",
    examples=[
        "Help me find grants for youth education programs",
        "Draft a cover letter for the Green Fund grant",
        "What grants are due next month?",
        "Summarize eligibility criteria for the Community Impact Grant",
    ],
)

if __name__ == "__main__":
    demo.launch()
# fix later
# works
# hmm
# trying
# fix later
# recheck this
