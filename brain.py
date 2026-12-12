"""BOB's offline fallback brain. No network calls or data uploads."""
from datetime import datetime


def understand(message: str) -> dict:
    text = message.strip().casefold()
    if not text:
        return {"intent": "empty", "text": text}

    groups = {
        "greeting": ("hello", "hi", "hey", "vanakkam", "வணக்கம்", "ஹாய்"),
        "time": ("time", "neram", "மணி", "நேரம்"),
        "date": ("date", "today", "indru", "தேதி", "இன்று"),
        "name": ("your name", "un peru", "who are you", "உன் பெயர்", "யார் நீ"),
        "help": ("help", "commands", "enna pannuva", "உதவி"),
        "thanks": ("thanks", "thank you", "nandri", "நன்றி"),
    }
    for intent, words in groups.items():
        if any(word in text for word in words):
            return {"intent": intent, "text": text}

    if text in {"exit", "quit", "bye", "close", "stop"}:
        return {"intent": "exit", "text": text}
    if text.startswith(("call ", "dial ", "phone ")):
        return {"intent": "external_action", "text": text}
    return {"intent": "unknown", "text": text}


def reply(message: str) -> str:
    intent = understand(message)["intent"]
    now = datetime.now()
    responses = {
        "empty": "Sollunga, naan kekkuren.",
        "greeting": "Vanakkam! BOB ready. Enna help venum?",
        "time": f"Ippo time: {now.strftime('%I:%M %p')}",
        "date": f"Innaiku date: {now.strftime('%d-%m-%Y')}",
        "name": "En peru BOB. Operation BOB-ku welcome!",
        "help": "Ippo basic text commands support pannuren. AI brain optional-ah connect pannalaam. Voice, calling, smart-home integrations innum setup aagala.",
        "thanks": "You're welcome! Vera enna help venum?",
        "external_action": "Calling integration innum connect aagala. Contact match + user confirmation illama call panna koodadhu.",
        "exit": "__EXIT__",
        "unknown": "Online AI key configure pannina open-ended questions-kum reply panna mudiyum. Ippo naan basic offline mode-la irukken.",
    }
    return responses[intent]
