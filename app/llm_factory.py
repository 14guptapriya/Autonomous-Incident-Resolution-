from langchain_groq import ChatGroq
from app.config import MODELS


def get_llm(model_name: str):
    return ChatGroq(
        model=MODELS[model_name],
        temperature=0
    )