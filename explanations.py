"""Optionaler OpenAI-kompatibler Textdienst. Nur qualitative Zusatzhinweise."""

import json
import os
import re
from urllib.request import Request, urlopen


def available():
    return bool(os.getenv("MATHEABI_AI_URL") and os.getenv("MATHEABI_AI_MODEL"))


def explanation(topic, reference):
    url = os.environ["MATHEABI_AI_URL"]
    body = {
        "model": os.environ["MATHEABI_AI_MODEL"],
        "messages": [
            {
                "role": "system",
                "content": "Erkläre auf Deutsch die vorgegebene mathematische Idee in maximal drei kurzen Sätzen für einen Leistungskurs. Bleibe streng bei der Referenz. Verwende keine Zahlen, Zahlenwörter, Rechnungen oder neuen Beispiele.",
            },
            {"role": "user", "content": topic + "\n" + reference},
        ],
    }
    headers = {"Content-Type": "application/json"}
    key = os.getenv("MATHEABI_AI_KEY")
    if key:
        headers["Authorization"] = "Bearer " + key
    request = Request(
        url, data=json.dumps(body).encode(), headers=headers, method="POST"
    )
    with urlopen(request, timeout=12) as response:
        result = json.load(response)["choices"][0]["message"]["content"].strip()
    if not result or len(result) > 1400 or re.search(r"\d|[=±√]", result):
        raise ValueError("Ungeeignete Antwort")
    return result
