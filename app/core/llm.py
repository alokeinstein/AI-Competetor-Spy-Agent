import os
from langchain_groq import ChatGroq

# TEACHING: Centralized LLM client.
# We use ChatGroq which provides fast inference for open-source models like Llama 3.
# This keeps the app fast and cheap/free.

def get_llm(temperature=0):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in environment variables")
        
    return ChatGroq(
        temperature=temperature,
        model_name="llama3-70b-8192", # Or "llama3-8b-8192" for faster/cheaper
        api_key=api_key
    )
