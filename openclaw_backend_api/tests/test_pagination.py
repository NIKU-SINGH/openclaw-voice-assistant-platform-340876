from fastapi.testclient import TestClient

from app.history import reset_store
from app.main import app

client = TestClient(app)


def test_first_page_returns_items():
    reset_store()
    for i in range(3):
        client.post("/history/u1", json={"role": "user", "text": f"m{i}"})
    body = client.get("/history/u1/page?page=1&page_size=2").json()
    assert body["total"] == 3
    assert len(body["items"]) >= 1
