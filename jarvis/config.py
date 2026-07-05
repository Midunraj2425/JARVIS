import os
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
MEMORY_FILE = DATA_DIR / "memory.json"
HISTORY_FILE = DATA_DIR / "chat_history.txt"

load_dotenv(ROOT_DIR / ".env")

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
OLLAMA_API_URL = f"{OLLAMA_BASE_URL}/v1"
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")
OLLAMA_API_KEY = os.getenv("OLLAMA_API_KEY", "ollama")

WAKE_WORD = os.getenv("WAKE_WORD", "jarvis").lower()
EXIT_PHRASE = os.getenv("EXIT_PHRASE", "goodbye").lower()

SYSTEM_PROMPT = (
    "You are JARVIS, a helpful voice assistant. "
    "Keep answers short and clear because they will be spoken aloud. "
    "Be friendly and practical."
)


def ensure_data_dir() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
