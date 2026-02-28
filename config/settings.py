import os
from dotenv import load_dotenv

load_dotenv()

MODEL_PROVIDER = "ollama"  # or "openai"
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OLLAMA_MODEL = "llama3"