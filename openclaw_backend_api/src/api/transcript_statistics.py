"""Local transcript counts with no normalization or external effects."""


# PUBLIC_INTERFACE
def summarize_transcript(text: str) -> dict:
    """Return string length, whitespace-word count, and casefolded unique count.

    Punctuation remains part of each token. Empty or whitespace-only text has
    no words, while whitespace still contributes to the character count.
    """
    character_count = len(text)
    words = text.split()
    word_count = len(words)
    unique_words = {word.casefold() for word in words}
    unique_word_count = len(unique_words)
    return {
        "character_count": character_count,
        "word_count": word_count,
        "unique_word_count": unique_word_count,
    }
