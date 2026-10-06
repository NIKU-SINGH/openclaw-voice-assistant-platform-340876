"""Local, punctuation-insensitive wake-phrase detection."""

import re


# PUBLIC_INTERFACE
def detect_wake_phrase(text: str, phrase: str) -> bool:
    """Match a contiguous casefolded Unicode word sequence.

    Punctuation separates tokens. A phrase without word tokens raises
    ValueError; non-string inputs raise TypeError. No normalization helper
    or external service is required.
    """
    if not isinstance(text, str) or not isinstance(phrase, str):
        raise TypeError("Text and phrase must be strings")
    text_tokens = re.findall(r"\w+", text.casefold())
    phrase_tokens = re.findall(r"\w+", phrase.casefold())
    if not phrase_tokens:
        raise ValueError("Phrase must contain at least one word token")
    phrase_length = len(phrase_tokens)
    # Compare token windows, never substrings or noncontiguous words.
    for start in range(len(text_tokens) - phrase_length + 1):
        if text_tokens[start:start + phrase_length] == phrase_tokens:
            return True
    return False
