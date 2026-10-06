"""Deterministic local intent classification without command execution."""

import re


# PUBLIC_INTERFACE
def classify_intent(text: str) -> str:
    """Classify Unicode word tokens as help, stop, time, or unknown.

    Matching is case-insensitive. Help takes precedence over stop/cancel,
    which takes precedence over time. This function performs no side effects.
    """
    tokens = set(re.findall(r"\w+", text.casefold()))
    if "help" in tokens:
        return "help"
    if tokens.intersection({"stop", "cancel"}):
        return "stop"
    if "time" in tokens:
        return "time"
    return "unknown"
