"""Small safety guards for external actions."""
import re

ACTION_PREFIXES = ("call ", "dial ", "send ", "message ", "unlock ", "turn on ", "turn off ")


def requires_confirmation(message: str) -> bool:
    """Flag requests that could affect people, accounts, or devices."""
    text = re.sub(r"\s+", " ", message.strip().casefold())
    return any(text.startswith(prefix) for prefix in ACTION_PREFIXES)
