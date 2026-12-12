# OPERATION BOB

**BOB — Personal AI Assistant**  
*One Voice. One Assistant. Total Control.*

A Python-first personal assistant. The repository is currently a prototype foundation, not a finished always-on desktop assistant.

## Current project features
- Tamil/Tanglish/English starter commands
- Offline date, time, greeting, and help responses
- Optional OpenAI-compatible chat API adapter
- Automatic offline fallback when no API key is configured or the request fails
- Safety guard for external actions such as calling, messaging, and device control
- WAV metadata inspection helper
- Automated unit tests through GitHub Actions

## Optional AI configuration
The AI adapter expects environment variables:
- BOB_API_KEY — secret API key from your chosen compatible provider
- BOB_API_BASE_URL — API base URL (defaults to OpenAI's v1 endpoint)
- BOB_MODEL — model name supported by that provider

Do not paste API keys into source files, commits, screenshots, or public issues. API usage may cost money depending on the provider. Without these variables, BOB remains in offline mode.

## Run (requires Python 3.10+)
No third-party Python packages are required for the current code.

    python main.py

Run tests:

    python -m unittest discover -s tests -v

## Files
- main.py — application entry point
- brain.py — offline intent handling
- ai_client.py — optional chat-completions API adapter
- security.py — external-action safety guard
- voice.py — voice integration placeholder
- audio_tools.py — WAV metadata helper
- tests/ — automated tests

## Not implemented yet
Microphone capture, speech recognition, text-to-speech, voice adaptation, phone calling, contacts, smart-home control, a graphical dashboard, and an always-on runtime are not connected. GitHub stores code and runs repository checks; it does not grant access to a laptop microphone, phone contacts, or home devices.

## Safety
BOB must not place calls, send messages, unlock anything, or operate devices without showing the exact intended action and receiving explicit user confirmation. Any future device wiring must use compatible hardware and adult supervision. Use voice recordings only with the speaker's permission.
