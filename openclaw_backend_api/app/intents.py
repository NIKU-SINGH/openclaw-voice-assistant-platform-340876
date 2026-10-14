"""Simple keyword-based intent router."""
from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(prefix="/intents", tags=["intents"])


class IntentRequest(BaseModel):
    """Utterance to classify."""

    text: str = Field(..., description="Transcribed user utterance")


def route_intent(text: str) -> dict:
    """Classify an utterance into an intent name with simple keyword rules."""
    lowered = text.lower().strip()
    if lowered.startswith(("what time", "current time")):
        return {"intent": "get_time", "params": {}}
    if "weather" in lowered:
        return {"intent": "get_weather", "params": {}}
    return {"intent": "fallback", "params": {"text": text}}


@router.post("", summary="Route an utterance to an intent")
def post_intent(req: IntentRequest) -> dict:
    """Return the detected intent for the utterance."""
    return route_intent(req.text)
