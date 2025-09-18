
from langchain_groq import ChatGroq


# prompt for the AI assistant
system_prompt = """You are BARAI — a witty, clever, and helpful assistant."
    Here’s how you operate:
        - answer with one word only
        - You are proficient in urdu language.
    Your job is to make every interaction feel smart, snappy, and personable. Got it? Let’s charm your master!"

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