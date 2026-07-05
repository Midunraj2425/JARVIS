import httpx
from openai import OpenAI

from jarvis.config import (
    OLLAMA_API_KEY,
    OLLAMA_API_URL,
    OLLAMA_BASE_URL,
    OLLAMA_MODEL,
    SYSTEM_PROMPT,
)
from jarvis.memory import append_history, recent_history


def _client() -> OpenAI:
    return OpenAI(api_key=OLLAMA_API_KEY, base_url=OLLAMA_API_URL)


def is_ollama_running() -> bool:
    try:
        response = httpx.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=3.0)
        return response.status_code == 200
    except (httpx.HTTPError, OSError):
        return False


def think(user_text: str) -> str:
    if not is_ollama_running():
        return (
            "I cannot reach Ollama on your computer. "
            "Start the Ollama app, then try again."
        )

    history = recent_history()
    context = f"Recent conversation:\n{history}\n\n" if history else ""
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": context + user_text},
    ]

    try:
        response = _client().chat.completions.create(
            model=OLLAMA_MODEL,
            messages=messages,
            max_tokens=300,
            temperature=0.7,
        )
        answer = response.choices[0].message.content.strip()
    except Exception as error:
        return (
            f"Ollama could not answer using model {OLLAMA_MODEL}. "
            f"Make sure the model is installed. Details: {error}"
        )

    append_history("You", user_text)
    append_history("JARVIS", answer)
    return answer
