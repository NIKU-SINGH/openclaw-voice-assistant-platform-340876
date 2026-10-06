from typing import Literal

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .intent_classification import classify_intent

app = FastAPI(
    title="OpenClaw Backend API",
    description="Health checks and deterministic local command classification.",
    version="1.0.0",
    openapi_tags=[
        {"name": "Health", "description": "Service availability."},
        {
            "name": "Commands",
            "description": "Local classification only; no commands are executed.",
        },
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
class IntentRequest(BaseModel):
    """Bounded text to classify; empty input has unknown intent."""

    text: str = Field(
        ...,
        strict=True,
        max_length=10_000,
        description="Text to classify, at most 10,000 characters.",
    )


# PUBLIC_INTERFACE
class IntentResponse(BaseModel):
    """The highest-precedence recognized intent."""

    intent: Literal["help", "stop", "time", "unknown"] = Field(
        ...,
        description="Whole-token intent with help, stop/cancel, time precedence.",
    )


@app.get("/", tags=["Health"], summary="Check service health")
# PUBLIC_INTERFACE
def health_check():
    """Return the unchanged service health message; accepts no parameters."""
    return {"message": "Healthy"}


@app.post(
    "/commands/classify",
    response_model=IntentResponse,
    tags=["Commands"],
    summary="Classify local command intent",
    description=(
        "Casefold and match whole Unicode word tokens. Help takes precedence "
        "over stop/cancel, then time; otherwise unknown. No command is executed."
    ),
    responses={422: {"description": "Missing, non-string, or oversized text."}},
)
# PUBLIC_INTERFACE
def classify_intent_route(request: IntentRequest) -> IntentResponse:
    """Accept bounded request.text and return its intent without executing it."""
    return IntentResponse(intent=classify_intent(request.text))
