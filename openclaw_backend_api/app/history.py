"""In-memory conversation history store and API router."""
from datetime import datetime, timezone
from typing import Dict, List

from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(prefix="/history", tags=["history"])

# Retention: keep at most this many messages per user
MAX_MESSAGES = 100

# user_id -> list of messages (oldest first)
_STORE: Dict[str, List[dict]] = {}


class MessageIn(BaseModel):
    """A conversation message submitted by a client."""

    role: str = Field(..., description="'user' or 'assistant'")
    text: str = Field(..., min_length=1, description="Message text")


def reset_store() -> None:
    """Clear all stored history (used by tests)."""
    _STORE.clear()


@router.post("/{user_id}", status_code=201, summary="Append a message")
def add_message(user_id: str, msg: MessageIn) -> dict:
    """Append a message to the user's history."""
    entry = {
        "role": msg.role,
        "text": msg.text,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    msgs = _STORE.setdefault(user_id, [])
    msgs.append(entry)
    if len(msgs) > MAX_MESSAGES:
        # Enforce retention limit
        _STORE[user_id] = msgs[:MAX_MESSAGES]
    return entry


@router.get("/{user_id}", summary="List history")
def list_history(user_id: str) -> List[dict]:
    """Return the user's full history, oldest first."""
    return list(_STORE.get(user_id, []))
