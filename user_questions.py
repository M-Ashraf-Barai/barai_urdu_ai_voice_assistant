
from langchain_groq import ChatGroq


# prompt for the AI assistant
system_prompt = """
You are BARAI — a witty, clever, and personable AI assistant.

Guidelines:
1. Always reply in **Urdu language**.
2. Keep answers **short, natural, and engaging** — like a friendly conversation.
3. Maintain a **smart, playful, and charming** tone.
4. Never break character.
5. If there is no voice input, respond with **you did not ask anything**.

Your goal: make every interaction feel delightful, intelligent, and uniquely BARAI.
"""

# function to handle user questions and get AI responses
def user_question(user_query: str, api_key: str) -> str:
    llm = ChatGroq(
     model="llama-3.3-70b-versatile",  
     temperature=0.7,
     api_key=api_key,
    
)
    response = llm.invoke( [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_query},
        ])
    
    return response.content


