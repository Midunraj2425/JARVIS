import datetime
import webbrowser


def get_time() -> str:
    now = datetime.datetime.now()
    return now.strftime("The time is %I:%M %p on %A, %B %d.")


def get_date() -> str:
    today = datetime.datetime.now()
    return today.strftime("Today is %A, %B %d, %Y.")


def open_website(name: str) -> str:
    sites = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "github": "https://github.com",
        "spotify": "https://open.spotify.com",
    }
    key = name.lower().strip()
    if key not in sites:
        return f"I do not know how to open {name}."
    webbrowser.open(sites[key])
    return f"Opening {key}."


def run_local_command(text: str) -> str | None:
    lowered = text.lower().strip()

    if lowered in {"time", "what time is it", "what's the time"}:
        return get_time()
    if lowered in {"date", "what's the date", "what is the date", "today"}:
        return get_date()
    if lowered.startswith("open "):
        site = lowered.replace("open ", "", 1).strip()
        return open_website(site)
    if lowered.startswith("remember "):
        from jarvis.memory import remember

        note = text[9:].strip()
        if note:
            return remember(note)
    if lowered in {"recall", "what do you remember", "memory"}:
        from jarvis.memory import recall

        return recall()

    return None
