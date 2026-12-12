"""
BOB Brain Module
Version 0.1

This is a rule-based starter brain. It does not call an online AI model
or send user data anywhere. Future AI providers can be connected here.
"""

from datetime import datetime


def understand(message: str) -> dict:
    """Convert a user message into a simple intent."""
    text = message.strip().lower()

    if not text:
        return {"intent": "empty", "text": text}

    if any(word in text for word in ("hello", "hi", "வணக்கம்", "vanakkam")):
        return {"intent": "greeting", "text": text}

    if any(word in text for word in ("time", "neram", "மணி")):
        return {"intent": "time", "text": text}

    if any(word in text for word in ("your name", "un peru", "உன் பெயர்")):
        return {"intent": "name", "text": text}

    if text in {"exit", "quit", "bye", "stop"}:
        return {"intent": "exit", "text": text}

    if "call " in text or text.startswith("call"):
        return {"intent": "call_request", "text": text}

    return {"intent": "unknown", "text": text}


def reply(message: str) -> str:
    """Generate a safe response for the recognized intent."""
    result = understand(message)
    intent = result["intent"]

    if intent == "empty":
        return "Sollunga, naan kekkuren."
    if intent == "greeting":
        return "Vanakkam! BOB ready. Enna help venum?"
    if intent == "time":
        return f"Ippo time: {datetime.now().strftime('%I:%M %p')}"
    if intent == "name":
        return "En peru BOB. Operation BOB-ku welcome!"
    if intent == "call_request":
        return (
            "Calling feature innum connect pannala. "
            "Phone permission and contact integration set up pannina piragu "
            "confirmation vaangi call initiate pannalaam."
        )
    if intent == "exit":
        return "__EXIT__"

    return (
        "Indha request-ai innum purinjukka train pannala. "
        "Konjam vera maari sollunga."
    )
