from fastapi.testclient import TestClient

from app.history import reset_store
from app.main import app

client = TestClient(app)


def setup_function():
    reset_store()


def test_history_roundtrip():
    client.post("/history/u1", json={"role": "user", "text": "hi"})
    assert [m["text"] for m in client.get("/history/u1").json()] == ["hi"]


def test_intent_weather():
    assert client.post("/intents", json={"text": "weather today"}).json()["intent"] == "get_weather"
