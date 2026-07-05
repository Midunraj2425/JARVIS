from jarvis.brain import think
from jarvis.config import EXIT_PHRASE, WAKE_WORD, ensure_data_dir
from jarvis.tools import run_local_command
from jarvis.voice import listen, speak


def process_command(text: str) -> str:
    local = run_local_command(text)
    if local is not None:
        return local
    return think(text)


def run_text_mode() -> None:
    ensure_data_dir()
    speak("JARVIS text mode is ready. Type your message and press Enter.")
    print("Type 'exit' to quit.\n")

    while True:
        try:
            text = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            speak("Goodbye.")
            break

        if not text:
            continue
        if text.lower() in {"exit", "quit", EXIT_PHRASE}:
            speak("Goodbye.")
            break

        reply = process_command(text)
        speak(reply)


def run_voice_mode() -> None:
    ensure_data_dir()
    speak(f"JARVIS is online. Say {WAKE_WORD}, then your command.")

    while True:
        heard = listen()
        if not heard:
            continue

        lowered = heard.lower()
        if EXIT_PHRASE in lowered or lowered in {"exit", "quit", "stop"}:
            speak("Goodbye.")
            break

        if WAKE_WORD not in lowered:
            continue

        command = lowered.replace(WAKE_WORD, "", 1).strip(" ,.!")
        if not command:
            speak("Yes?")
            command_text = listen(timeout=8)
            if not command_text:
                continue
            command = command_text

        reply = process_command(command)
        speak(reply)
