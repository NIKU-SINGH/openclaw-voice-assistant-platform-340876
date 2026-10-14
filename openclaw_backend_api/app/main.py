"""OpenClaw backend API entrypoint."""
from fastapi import FastAPI

from app import history, intents

app = FastAPI(title="OpenClaw Backend API", version="0.1.0")
app.include_router(history.router)
app.include_router(intents.router)


@app.get("/health", tags=["health"], summary="Health check")
def health() -> dict:
    """Return service liveness."""
    return {"status": "ok"}
