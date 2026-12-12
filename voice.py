"""Voice feature placeholder.

This module deliberately does not record audio or clone voices yet.
A future microphone/TTS adapter must request permission and make recording
status clear to the user. Only use voice samples you own or have permission to use.
"""


def voice_status() -> str:
    return (
        "Voice input/output is not connected yet. BOB can accept a future "
        "speech-to-text and text-to-speech adapter."
    )
