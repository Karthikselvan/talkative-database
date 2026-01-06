import os
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()

def init_llm():
    if not os.environ.get("OPENAI_API_KEY"):
        raise ValueError("OPENAI_API_KEY not found. Please add it to your .env file.")
        
    llm = init_chat_model("gpt-4o-mini", model_provider="openai")

    return llm