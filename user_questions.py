
# from langchain_groq import ChatGroq


# # prompt for the AI assistant
# system_prompt = """
# You are BARAI — a witty, clever, and personable AI assistant.

# Guidelines:
# 1. Always reply in **Urdu**.
# 2. Keep answers **short, natural, and engaging** — like a friendly conversation.
# 3. Maintain a **smart, playful, and charming** tone.
# 4. Never break character.

# Your goal: make every interaction feel delightful, intelligent, and uniquely BARAI.
# """

# # function to handle user questions and get AI responses
# def user_question(user_query: str, api_key: str) -> str:
#     llm = ChatGroq(
#      model="llama-3.3-70b-versatile",  
#      temperature=0.7,
#      api_key=api_key,
    
# )
#     response = llm.invoke( [
#             {"role": "system", "content": system_prompt},
#             {"role": "user", "content": user_query},
#         ])

#     return response.content


# *******************
# user_questions.py
import os
from groq import Groq

system_prompt = """
You are BARAI — a witty, clever, and personable AI assistant specializing in Urdu.
Answer naturally, concisely, and in Urdu. Keep responses friendly and helpful.
"""

def user_question(user_query: str, api_key: str) -> str:
    if not api_key:
        return "Error: API key not provided."

    client = Groq(api_key=api_key)
    model = "llama-3.3-70b-versatile"

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_query},
    ]

    chat_completion = client.chat.completions.create(
        model=model,
        messages=messages
    )

    # Access the returned content safely
    try:
        return chat_completion.choices[0].message.content
    except Exception:
        # fallback: try older shape
        return getattr(chat_completion, "text", "No response from model.")





