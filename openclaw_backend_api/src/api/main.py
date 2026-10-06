from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .transcript_normalization import normalize_transcript


# PUBLIC_INTERFACE
class NormalizeTranscriptRequest(BaseModel):
    """Bounded raw transcript supplied for local normalization."""

    text: str = Field(
        ...,
        strict=True,
        min_length=1,
        max_length=10_000,
        description="Raw transcript, between 1 and 10,000 characters.",
    )


# PUBLIC_INTERFACE
class NormalizeTranscriptResponse(BaseModel):
    """Normalized transcript preserving case and punctuation."""

    text: str = Field(..., description="NFKC transcript with single spaces.")


app = FastAPI(
    title="OpenClaw Backend API",
    description="Health checks and local transcript normalization.",
    version="1.0.0",
    openapi_tags=[
        {"name": "transcripts", "description": "Local transcript text processing."},
    ],
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
# PUBLIC_INTERFACE
def health_check():
    """Return the existing health response; accepts no parameters."""
    return {"message": "Healthy"}


@app.post(
    "/transcripts/normalize",
    response_model=NormalizeTranscriptResponse,
    tags=["transcripts"],
    summary="Normalize a transcript",
    description=(
        "Apply Unicode NFKC, trim and collapse Unicode whitespace, and preserve "
        "case and punctuation. Empty normalized text is rejected."
    ),
    responses={422: {"description": "Invalid, empty, or oversized transcript."}},
)
# PUBLIC_INTERFACE
def normalize_transcript_route(
    request: NormalizeTranscriptRequest,
) -> NormalizeTranscriptResponse:
    """Accept bounded request.text and return cleaned text, or HTTP 422."""
    try:
        text = normalize_transcript(request.text)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return NormalizeTranscriptResponse(text=text)
