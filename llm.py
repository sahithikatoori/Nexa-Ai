from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key="gsk_your_actual_key_here")

# in-memory conversation history (multi-turn memory)
conversation_history = []

SYSTEM_PROMPTS = {
    "default": """You are NexaAI, a smart AI assistant that is far more capable than Alexa.
You can reason deeply, compare products, answer complex questions, give recommendations,
and help with home automation. You are concise, helpful, and friendly.
When comparing products, structure your response clearly with pros/cons.
When answering questions, be direct and give actionable answers.
Keep responses under 3 sentences unless detail is truly needed.""",

    "home_automation": """You are NexaAI controlling a smart home.
The user wants to control a device. Respond as if you have executed the command.
Confirm what you did in a natural, friendly way. Keep it to 1 sentence.""",

    "product": """You are NexaAI, a smart product advisor.
Compare products clearly. List the top 3 differences. Give a clear recommendation at the end.
Be direct — say which product is better and why in simple terms."""
}


def get_llm_response(user_message: str, mode: str = "default") -> str:
    system = SYSTEM_PROMPTS.get(mode, SYSTEM_PROMPTS["default"])

    # add user message to history
    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    # keep last 20 messages to avoid token overflow
    recent_history = conversation_history[-20:]

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system},
                *recent_history
            ],
            max_tokens=512,
            temperature=0.7
        )
        reply = response.choices[0].message.content

        # save assistant reply to memory
        conversation_history.append({
            "role": "assistant",
            "content": reply
        })

        return reply

    except Exception as e:
        return f"Sorry, I ran into an error: {str(e)}"


def clear_history():
    global conversation_history
    conversation_history = []


def get_history():
    return conversation_history
