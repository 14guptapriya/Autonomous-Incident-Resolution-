import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

MODELS = {
    "qwen": "qwen/qwen3-32b",
    "llama": "llama-3.3-70b-versatile"
}