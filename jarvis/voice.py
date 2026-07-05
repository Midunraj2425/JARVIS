import speech_recognition as sr
import pyttsx3


_engine = None


def _get_engine():
    global _engine
    if _engine is None:
        _engine = pyttsx3.init()
        _engine.setProperty("rate", 175)
    return _engine


def speak(text: str) -> None:
    print(f"JARVIS: {text}")
    engine = _get_engine()
    engine.say(text)
    engine.runAndWait()


def listen(timeout: int = 5, phrase_limit: int = 8) -> str | None:
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_limit)
        except sr.WaitTimeoutError:
            return None

    try:
        text = recognizer.recognize_google(audio)
        print(f"You: {text}")
        return text
    except sr.UnknownValueError:
        speak("Sorry, I did not catch that.")
        return None
    except sr.RequestError as error:
        speak(f"Speech service error: {error}")
        return None
