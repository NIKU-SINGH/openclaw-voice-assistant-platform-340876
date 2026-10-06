"""Regression tests for standalone normalization and its HTTP contract."""

import pytest
from fastapi.testclient import TestClient

from src.api.main import app
from src.api.transcript_normalization import normalize_transcript

client = TestClient(app)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("  Ｈｅｌｌｏ ① ﬁ!  ", "Hello 1 fi!"),
        ("\tHello\n\rworld\t", "Hello world"),
        ("\u2003Hello\u00a0world\u202f!\u2003", "Hello world !"),
        (" Keep CASE, punctuation?! ", "Keep CASE, punctuation?!"),
        ("Cafe\u0301", "Café"),
        ("Hello world!", "Hello world!"),
    ],
)
# PUBLIC_INTERFACE
def test_helper_normalizes(text, expected):
    """Verify NFKC, whitespace cleanup, and case/punctuation preservation."""
    assert normalize_transcript(text) == expected
    assert normalize_transcript(expected) == expected


@pytest.mark.parametrize("text", ["", " \t\n\r", "\u00a0\u2003\u202f"])
# PUBLIC_INTERFACE
def test_helper_rejects_empty(text):
    """Reject input whose normalized representation has no words."""
    with pytest.raises(ValueError, match="non-whitespace"):
        normalize_transcript(text)


# PUBLIC_INTERFACE
def test_http_normalizes():
    """Exercise the production helper through the reachable HTTP route."""
    response = client.post(
        "/transcripts/normalize", json={"text": "\tＨｅｌｌｏ\nWorld! "}
    )
    assert response.status_code == 200
    assert response.json() == {"text": "Hello World!"}


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"text": None},
        {"text": 123},
        {"text": True},
        {"text": []},
        {"text": {}},
        {"text": ""},
        {"text": "\t\n\u2003"},
        {"text": "a" * 10_001},
    ],
)
# PUBLIC_INTERFACE
def test_http_rejects_invalid_input(payload):
    """Missing, nonstring, blank, and oversized values produce HTTP 422."""
    response = client.post("/transcripts/normalize", json=payload)
    assert response.status_code == 422
    assert "detail" in response.json()


# PUBLIC_INTERFACE
def test_http_accepts_maximum_length():
    """Accept exactly 10,000 raw characters without truncation."""
    text = "a" * 10_000
    response = client.post("/transcripts/normalize", json={"text": text})
    assert response.status_code == 200
    assert response.json() == {"text": text}


# PUBLIC_INTERFACE
def test_root_compatibility():
    """Keep the starter health endpoint unchanged."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Healthy"}


# PUBLIC_INTERFACE
def test_openapi_contract():
    """Expose bounded required input, response schema, and error documentation."""
    schema = client.get("/openapi.json").json()
    operation = schema["paths"]["/transcripts/normalize"]["post"]
    request = schema["components"]["schemas"]["NormalizeTranscriptRequest"]
    assert request["required"] == ["text"]
    assert request["properties"]["text"]["maxLength"] == 10_000
    assert operation["tags"] == ["transcripts"]
    assert "422" in operation["responses"]
    assert operation["responses"]["200"]["content"]["application/json"]["schema"][
        "$ref"
    ].endswith("/NormalizeTranscriptResponse")
