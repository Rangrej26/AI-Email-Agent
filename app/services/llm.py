"""
LLM configuration using LangChain and Groq.
"""
from langchain_groq import ChatGroq
from app.config import get_settings

settings=get_settings()

llm=ChatGroq(
    api_key=settings.groq_api_key,
    model=settings.chat_model,
    temperature=0.2,
)
