"""Focused standalone helper and HTTP contract regression tests."""

import pytest
from fastapi.testclient import TestClient

from src.api.main import app
from src.api.wake_phrase import detect_wake_phrase


@pytest.mark.parametrize(
    "text,phrase,expected",
    [
        ("Please OPEN CLAW now", "open claw", True),
        ("Open, claw!", "open claw", True),
        ("open—claw", "OPEN CLAW", True),
        ("open\t\nclaw", "open claw", True),
        ("Straße bereit", "STRASSE", True),
        ("你好，世界", "你好 世界", True),
        ("reopen claw", "open claw", False),
        ("open claws", "open claw", False),
        ("open the claw", "open claw", False),
        ("claw open", "open claw", False),
        ("open", "open claw", False),
        ("", "open claw", False),
        ("open open claw", "open claw", True),
        ("open claw open claw", "open claw", True),
        ("wake_123 now", "wake_123", True),
    ],
)
def test_token_matching(text, phrase, expected):
    assert detect_wake_phrase(text, phrase) is expected


@pytest.mark.parametrize("phrase", ["", " \t\n", "!?—"])
def test_tokenless_phrase_rejected(phrase):
    with pytest.raises(ValueError):
        detect_wake_phrase("open claw", phrase)


@pytest.mark.parametrize("text,phrase", [(None, "open"), ("open", 1)])
def test_helper_requires_strings(text, phrase):
    with pytest.raises(TypeError):
        detect_wake_phrase(text, phrase)


client = TestClient(app)


@pytest.mark.parametrize(
    "payload,expected",
    [
        ({"text": "OPEN, CLAW!"}, True),
        ({"text": "reopen claw"}, False),
        ({"text": ""}, False),
        ({"text": "Straße", "phrase": "STRASSE"}, True),
        ({"text": "x" * 10000, "phrase": "x" * 100}, False),
        ({"text": "open the claw"}, False),
    ],
)
def test_endpoint_success(payload, expected):
    response = client.post("/transcripts/wake-phrase", json=payload)
    assert response.status_code == 200
    assert response.json() == {"detected": expected}


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"text": None},
        {"text": 123},
        {"text": []},
        {"text": "x" * 10001},
        {"text": "open", "phrase": ""},
        {"text": "open", "phrase": " \t\n"},
        {"text": "open", "phrase": "!?—"},
        {"text": "open", "phrase": "x" * 101},
        {"text": "open", "phrase": None},
        {"text": "open", "phrase": 123},
        {"text": "open", "phrase": []},
    ],
)
def test_endpoint_invalid_input(payload):
    response = client.post("/transcripts/wake-phrase", json=payload)
    assert response.status_code == 422
    assert "detail" in response.json()


def test_root_compatibility():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Healthy"}


def test_openapi_contract():
    schema = client.get("/openapi.json").json()
    operation = schema["paths"]["/transcripts/wake-phrase"]["post"]
    assert operation["tags"] == ["Transcripts"]
    assert "422" in operation["responses"]
    request = schema["components"]["schemas"]["WakePhraseRequest"]
    assert request["required"] == ["text"]
    assert request["properties"]["text"]["maxLength"] == 10000
    assert request["properties"]["phrase"]["maxLength"] == 100
    assert request["properties"]["phrase"]["default"] == "open claw"
    result = schema["components"]["schemas"]["WakePhraseResponse"]
    assert result["properties"]["detected"]["type"] == "boolean"
