"""Optional OpenAI-compatible chat API adapter.

Set BOB_API_KEY, BOB_API_BASE_URL, and BOB_MODEL as environment variables.
No key is bundled in this repository. If no key is configured, BOB stays offline.
"""
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def ask_ai(message: str) -> str | None:
    api_key = os.getenv("BOB_API_KEY", "").strip()
    base_url = os.getenv("BOB_API_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = os.getenv("BOB_MODEL", "").strip()

    if not api_key or not model:
        return None

    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are BOB, a helpful personal assistant. "
                    "Understand Tamil, Tanglish, and English. Reply naturally "
                    "in the language the user uses. Never claim to have performed "
                    "calls, sent messages, or controlled devices."
                ),
            },
            {"role": "user", "content": message},
        ],
        "temperature": 0.6,
    }
    request = Request(
        f"{base_url}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urlopen(request, timeout=25) as response:
            data = json.loads(response.read().decode("utf-8"))
        answer = data["choices"][0]["message"]["content"]
        return answer.strip() if isinstance(answer, str) and answer.strip() else None
    except (HTTPError, URLError, TimeoutError, OSError, ValueError, KeyError, IndexError):
        return None
