# OPERATION BOB

**BOB — Personal AI Assistant**  
*One Voice. One Assistant. Total Control.*

BOB is a Python-first personal assistant project. This repository currently contains an **offline starter prototype**, not a finished always-on assistant.

## Current features
- Tamil/Tanglish/English starter text commands
- Local date and time responses
- Basic command routing
- Safety flag for requests that could call people, send messages, or control devices
- WAV metadata inspection helper (standard library only)

## Not connected yet
- Online AI model / API key
- Microphone speech recognition or spoken replies
- Voice training or voice cloning
- Phone contacts and calling
- Smart-home devices
- Background/always-on desktop runtime

These features need a suitable runtime, permissions, and (where relevant) compatible services/devices. GitHub stores the source code; it does not by itself run a desktop assistant or access your microphone, contacts, or home devices.

## Run locally (when Python is available)
Requires Python 3.10 or newer. No third-party packages are needed for the current prototype.

```bash
python main.py
```

## Project files
- `main.py` — command-line entry point
- `brain.py` — offline intent handling and replies
- `security.py` — external-action safety flag
- `voice.py` — voice integration placeholder
- `audio_tools.py` — WAV metadata helper

## Safety
BOB must never place a call, send a message, unlock something, or operate a device without showing the intended action and receiving explicit user confirmation. Do not store API keys or private audio in public source files. Use voice recordings only with the speaker's permission.

## Status
Prototype foundation — version 0.2.
