"""Local transcript cleanup without changing case or punctuation."""

import unicodedata


# PUBLIC_INTERFACE
def normalize_transcript(text: str) -> str:
    """Return NFKC text with collapsed whitespace; raise ValueError if empty."""
    normalized = unicodedata.normalize("NFKC", text)
    trimmed = normalized.strip()
    words = trimmed.split()
    cleaned = " ".join(words)
    if not cleaned:
        raise ValueError("Transcript must contain non-whitespace text")
    return cleaned
