from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator

from .wake_phrase import detect_wake_phrase


# PUBLIC_INTERFACE
class WakePhraseRequest(BaseModel):
    """Bounded transcript and optional wake phrase for local detection."""

    text: str = Field(
        ..., strict=True, max_length=10000,
        description="Transcript to search, up to 10,000 characters.",
    )
    phrase: str = Field(
        default="open claw", strict=True, min_length=1, max_length=100,
        description="Wake phrase with at least one Unicode word token.",
    )

    # PUBLIC_INTERFACE
    @field_validator("phrase")
    @classmethod
    def validate_phrase(cls, value: str) -> str:
        """Reject phrases without word tokens; return valid input unchanged."""
        detect_wake_phrase("", value)
        return value


# PUBLIC_INTERFACE
class WakePhraseResponse(BaseModel):
    """Result of contiguous whole-token wake-phrase detection."""

    detected: bool = Field(
        ..., description="Whether the phrase occurs as contiguous word tokens.",
    )


app = FastAPI(
    title="OpenClaw Backend API",
    description="Health checks and local transcript wake-phrase detection.",
    version="1.0.0",
    openapi_tags=[
        {"name": "Health", "description": "Application health checks."},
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
@app.get("/", tags=["Health"], summary="Check application health")
def health_check():
    """Return the unchanged health message; accepts no parameters."""
    return {"message": "Healthy"}


# PUBLIC_INTERFACE
@app.post(
    "/transcripts/wake-phrase",
    response_model=WakePhraseResponse,
    tags=["Transcripts"],
    summary="Detect a wake phrase",
    description=(
        "Match contiguous, casefolded Unicode word tokens. Punctuation "
        "separates tokens; substrings and noncontiguous words do not match. "
        "The default phrase is 'open claw'."
    ),
    responses={422: {"description": "Invalid input type, size, or phrase."}},
)
def detect_wake_phrase_route(request: WakePhraseRequest) -> WakePhraseResponse:
    """Search request.text for request.phrase and return a detected boolean.

    Both inputs are bounded strings. Invalid or tokenless phrases return 422.
    Processing is local and has no persistent or external effects.
    """
    return WakePhraseResponse(
        detected=detect_wake_phrase(request.text, request.phrase),
    )
