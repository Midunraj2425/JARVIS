import json
from pathlib import Path

from jarvis.config import HISTORY_FILE, MEMORY_FILE, ensure_data_dir


def load_memory() -> dict:
    ensure_data_dir()
    if not MEMORY_FILE.exists():
        return {"notes": []}
    try:
        return json.loads(MEMORY_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {"notes": []}


def save_memory(data: dict) -> None:
    ensure_data_dir()
    MEMORY_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


def remember(note: str) -> str:
    data = load_memory()
    data["notes"].append(note.strip())
    save_memory(data)
    return f"Okay, I will remember: {note}"


def recall() -> str:
    data = load_memory()
    notes = data.get("notes", [])
    if not notes:
        return "I do not have anything saved yet."
    return "Here is what I remember: " + "; ".join(notes[-5:])


def append_history(role: str, text: str) -> None:
    ensure_data_dir()
    line = f"{role}: {text}\n"
    with HISTORY_FILE.open("a", encoding="utf-8") as handle:
        handle.write(line)


def recent_history(limit: int = 10) -> str:
    if not HISTORY_FILE.exists():
        return ""
    lines = HISTORY_FILE.read_text(encoding="utf-8").strip().splitlines()
    return "\n".join(lines[-limit:])
