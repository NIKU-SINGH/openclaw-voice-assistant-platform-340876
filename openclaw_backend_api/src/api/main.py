from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, StrictStr

from .transcript_statistics import summarize_transcript

app = FastAPI(
    title="OpenClaw Backend API",
    description="Health checks and deterministic local transcript statistics.",
    version="1.0.0",
    openapi_tags=[
        {"name": "Health", "description": "Service health checks."},
        {"name": "Transcripts", "description": "Local transcript processing."},
    ],
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# PUBLIC_INTERFACE
class TranscriptStatisticsRequest(BaseModel):
    """Bounded original transcript input; empty strings are accepted."""

    text: StrictStr = Field(
        ...,
        max_length=10_000,
        description="Original text, up to 10,000 characters; may be empty.",
    )


# PUBLIC_INTERFACE
class TranscriptStatisticsResponse(BaseModel):
    """Counts measured without normalization or punctuation removal."""

    character_count: int = Field(
        ..., ge=0, description="Python string length, including whitespace."
    )
    word_count: int = Field(
        ..., ge=0, description="Number of tokens from Unicode whitespace splitting."
    )
    unique_word_count: int = Field(
        ..., ge=0,
        description="Distinct casefolded whitespace tokens; punctuation is retained.",
    )


@app.get("/", tags=["Health"], summary="Check service health")
# PUBLIC_INTERFACE
def health_check():
    """Return the unchanged health message; accepts no parameters."""
    return {"message": "Healthy"}


@app.post(
    "/transcripts/statistics",
    response_model=TranscriptStatisticsResponse,
    tags=["Transcripts"],
    summary="Count transcript characters and words",
    description=(
        "Count original Python string characters, whitespace-delimited words, "
        "and casefolded unique words. Punctuation remains part of a word. "
        "Empty text returns three zeros; whitespace-only text has no words."
    ),
    responses={422: {"description": "Missing, non-string, or oversized text."}},
)
# PUBLIC_INTERFACE
def transcript_statistics_route(
    request: TranscriptStatisticsRequest,
) -> dict:
    """Accept bounded text and return character, word, and unique-word counts.

    Args:
        request: Original string of at most 10,000 characters.

    Returns:
        Three nonnegative counts using original length and whitespace tokens.
    """
    return summarize_transcript(request.text)
