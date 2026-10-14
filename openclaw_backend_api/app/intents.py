"""Simple keyword-based intent router."""
import re

from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(prefix="/intents", tags=["intents"])


class IntentRequest(BaseModel):
    """Utterance to classify."""

    text: str = Field(..., description="Transcribed user utterance")


_TIMER_RE = re.compile(r"timer for (\d+) (second|minute|hour)s?")
_UNIT_SECONDS = {"second": 1, "minute": 60, "hour": 360}


def _to_seconds(amount: int, unit: str) -> int:
    """Convert a timer amount in the given unit to seconds."""
    return amount * _UNIT_SECONDS[unit]


def route_intent(text: str) -> dict:
    """Classify an utterance into an intent name with simple keyword rules."""
    lowered = text.lower().strip()
    timer = _TIMER_RE.search(lowered)
    if timer:
        return {"intent": "set_timer", "params": {"seconds": _to_seconds(int(timer.group(1)), timer.group(2))}}
    if lowered.startswith(("what time", "current time")):
        return {"intent": "get_time", "params": {}}
    if "weather" in lowered:
        return {"intent": "get_weather", "params": {}}
    return {"intent": "fallback", "params": {"text": text}}


@router.post("", summary="Route an utterance to an intent")
def post_intent(req: IntentRequest) -> dict:
    """Return the detected intent for the utterance."""
    return route_intent(req.text)
