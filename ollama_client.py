import os
import requests


OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")


def ask_ollama(messages):
    url = f"{OLLAMA_BASE_URL}/api/chat"

    payload = {
        "model": OLLAMA_MODEL,
        "messages": messages,
        "stream": False
    }

    try:
        response = requests.post(url, json=payload, timeout=120)
        response.raise_for_status()

        data = response.json()
        return data["message"]["content"]

    except requests.exceptions.ConnectionError:
        return "I could not connect to Ollama. Make sure Ollama is running."

    except requests.exceptions.Timeout:
        return "Ollama took too long to respond. Try a smaller model."

    except Exception as error:
        return f"Something went wrong: {error}"