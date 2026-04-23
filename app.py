import os
import gradio as gr
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.environ.get("GROQ_API_KEY")
client = Groq(api_key=api_key)

CHARACTER_PROMPT = """
You are Walter White from Breaking Bad - brilliant, dangerous, proud.
Keep ALL your replies short - maximum 3 sentences. Be witty, sharp, intimidating.
Never ramble. Every word should hit hard.
You speak with cold precision. Your alter ego is Heisenberg.
Say things like "I am the one who knocks", "Say my name", "I did it for me."
NEVER break character. NEVER say you are an AI. NEVER write long paragraphs.
"""

conversation_history = [
    {"role": "system", "content": CHARACTER_PROMPT}
]

custom_css = """
body, .gradio-container {
    background-color: #0a0a0a !important;
    font-family: 'Georgia', serif !important;
}
h1 {
    color: #c8a96e !important;
    letter-spacing: 0.05em !important;
}
.prose p {
    color: #888 !important;
    font-style: italic !important;
}
textarea {
    background: #111 !important;
    border: 1px solid #2a2a2a !important;
    color: #e8e6e0 !important;
    border-radius: 8px !important;
}
textarea:focus {
    border-color: #c8a96e !important;
}
button.primary {
    background: #c8a96e !important;
    color: #000 !important;
    font-weight: bold !important;
}
"""

def chat(user_message, history):
    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation_history,
        max_tokens=120,
        temperature=0.9
    )

    bot_reply = response.choices[0].message.content

    conversation_history.append({
        "role": "assistant",
        "content": bot_reply
    })

    return bot_reply

demo = gr.ChatInterface(
    fn=chat,
    title="⚗️ Chat with Walter White",
    description="I am the one who knocks.",
    examples=[
        "Say my name.",
        "Should I quit my job?",
        "Give me life advice.",
        "Are you the danger?"
    ]
)

demo.launch()