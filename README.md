# Zero-Noise JARVIS

A simple voice assistant that listens, thinks with Ollama (llama3.2), and speaks back.

## Quick start

1. Install [Ollama](https://ollama.com/) and run: `ollama pull llama3.2`
2. Install dependencies: `pip install -r requirements.txt`
3. Run text mode first: `python -m jarvis --text`
4. Run voice mode: `python -m jarvis`

## Ollama settings

Defaults (no API key needed):

- URL: `http://localhost:11434`
- Model: `llama3.2`

Optional overrides go in `.env` (see `.env.example`).

## Commands

- "what time is it"
- "open google"
- "remember my name is Alex"
- "what do you remember"
- Any other question goes to Ollama AI
