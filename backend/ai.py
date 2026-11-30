import os

from dotenv import load_dotenv
from groq import Groq
from personality import SYSTEM_PROMPT

load_dotenv()
client = Groq(api_key =os.getenv("GROQ_API_KEY"))

def ask_baymax(message):
    completion= client.chat.completions.create(
        model = "qwen/qwen3.8-27b",
        messages =[
            {
                "role":"system",
                "content":SYSTEM_PROMPT},
                {
                "role":"user",
                "content":message
            }
        ]
    )

    return completion.choices[0].message.content


