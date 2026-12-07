# imports

import os
from openai import OpenAI
from context import TWIN_SYSTEM_PROMPT
from tools import tools, handle_tool_calls
from styles import CSS, JS, EXAMPLES
from dotenv import load_dotenv
import gradio as gr

load_dotenv(override=True)
anthropic_api_key = os.getenv('ANTHROPIC_API_KEY')

ANTHROPIC_BASE_URL = "https://api.anthropic.com/v1/"
anthropic = OpenAI(api_key=anthropic_api_key, base_url=ANTHROPIC_BASE_URL)

MODEL = "claude-haiku-5-5"

REFUSAL_MESSAGE = (
    "I'm sorry, but I don't have the right to answer those questions as an AI digital twin. "
    "I can only talk about my professional career, background, skills and experience. "
    "Is there anything work-related I can help you with?"
)

def is_work_related(user_message, reply):
    """Second LLM call: checks that the drafted reply is strictly about work/career topics."""
    check_messages = [
        {"role": "system", "content": (
            "You are a strict content classifier for a professional digital twin chatbot. "
            "Decide whether the ASSISTANT REPLY is strictly related to work only: the person's career, "
            "background, skills, experience, projects, or professional topics. "
            "Casual chat, general knowledge, personal, or off-topic content is NOT work-related. "
            "Answer with exactly one word: YES if work-related, NO otherwise."
        )},
        {"role": "user", "content": f"USER QUESTION:\n{user_message}\n\nASSISTANT REPLY:\n{reply}"},
    ]
    verdict = anthropic.chat.completions.create(model=MODEL, messages=check_messages)
    print(verdict.choices[0].message)
    return verdict.choices[0].message.content.strip().upper().startswith("YES")

def chat(message, history):
    messages = [{"role": "system", "content": TWIN_SYSTEM_PROMPT}] + history + [{"role": "user", "content": message}]
    response = anthropic.chat.completions.create(model=MODEL, messages=messages, tools=tools)
    while response.choices[0].finish_reason == "tool_calls":
        message = response.choices[0].message
        tool_calls = message.tool_calls
        results = handle_tool_calls(tool_calls)
        print("MESSAGES", messages, flush=True)
        messages.append(message)
        messages.extend(results)
        response = anthropic.chat.completions.create(model=MODEL, messages=messages, tools=tools)
    
    reply = response.choices[0].message.content
    print(response)
    
    # Second LLM call: evaluate whether the reply is strictly work-related
    if not is_work_related(message, reply):
        return REFUSAL_MESSAGE
    
    return reply

if __name__ == "__main__":
    gr.ChatInterface(
        chat,
        examples=EXAMPLES,
        title="Digital Twin",
        description="Talk to my AI twin about my career",
        chatbot=gr.Chatbot(show_label=False),
    ).launch(css=CSS, js=JS, theme=gr.themes.Base())
