"""
OPERATION BOB
A Python-first personal assistant foundation.

This first version uses only Python's standard library.
It is a starter command-line shell, not yet a connected AI, phone dialer,
voice recognizer, or smart-home controller.
"""

from datetime import datetime


ASSISTANT_NAME = "BOB"


def respond(message: str) -> str:
    text = message.strip().lower()

    if not text:
        return "Sollunga, naan kekkuren."

    if any(word in text for word in ("hello", "hi", "வணக்கம்", "vanakkam")):
        return "Vanakkam! BOB ready. Enna help venum?"

    if "time" in text or "neram" in text or "மணி" in text:
        return f"Ippo time: {datetime.now().strftime('%I:%M %p')}"

    if "your name" in text or "un peru" in text or "உன் பெயர்" in text:
        return "En peru BOB. Operation BOB-ku welcome!"

    if text in {"exit", "quit", "bye", "stop"}:
        return "__EXIT__"

    return (
        "Indha command-ai innum connect pannala. "
        "Next versions-la AI brain, voice, calling, attachments "
        "and smart-home modules add pannuvom."
    )


def main() -> None:
    print("=" * 42)
    print(" OPERATION BOB | PERSONAL ASSISTANT")
    print("=" * 42)
    print("BOB: Vanakkam! Naan ready. Type 'exit' to close.\n")

    while True:
        try:
            user_message = input("YOU: ")
        except (EOFError, KeyboardInterrupt):
            print("\nBOB: Seri, appuram pesalaam!")
            break

        answer = respond(user_message)
        if answer == "__EXIT__":
            print("BOB: Seri, appuram pesalaam!")
            break

        print(f"BOB: {answer}\n")


if __name__ == "__main__":
    main()
