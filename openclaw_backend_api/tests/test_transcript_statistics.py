"""Exact semantics and HTTP contracts for transcript statistics."""

import pytest
from fastapi.testclient import TestClient

from src.api.main import app
from src.api.transcript_statistics import summarize_transcript

client = TestClient(app)

CASES = [
    ("", (0, 0, 0)),
    (" \t\n", (3, 0, 0)),
    ("Hello hello HELLO", (17, 3, 1)),
    ("one two one", (11, 3, 2)),
    ("hello hello, HELLO!", (19, 3, 3)),
    ("Straße STRASSE straße", (21, 3, 1)),
    ("猫\u2003猫\t犬\n", (6, 3, 2)),
    ("😀 e\u0301 é", (6, 3, 3)),
    ("Ａ A", (3, 2, 2)),
    ("one\u00a0two\r\nthree", (14, 3, 3)),
]


def expected_counts(counts):
    """Build the documented response shape from explicit expected counts."""
    return dict(zip(
        ("character_count", "word_count", "unique_word_count"), counts
    ))


@pytest.mark.parametrize("text, counts", CASES)
def test_helper_exact_semantics(text, counts):
    assert summarize_transcript(text) == expected_counts(counts)


@pytest.mark.parametrize("text, counts", CASES)
def test_endpoint_exact_semantics(text, counts):
    response = client.post("/transcripts/statistics", json={"text": text})
    assert response.status_code == 200
    assert response.json() == expected_counts(counts)


@pytest.mark.parametrize("payload", [
    {}, {"text": None}, {"text": 123}, {"text": True},
    {"text": []}, {"text": {}}, {"text": "x" * 10_001},
])
def test_invalid_input_returns_422(payload):
    response = client.post("/transcripts/statistics", json=payload)
    assert response.status_code == 422


@pytest.mark.parametrize("text", ["x" * 10_000, "😀" * 10_000, " " * 10_000])
def test_maximum_character_boundary(text):
    response = client.post("/transcripts/statistics", json={"text": text})
    assert response.status_code == 200
    assert response.json() == summarize_transcript(text)


def test_health_remains_unchanged():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Healthy"}


def test_openapi_documents_contract():
    schema = client.get("/openapi.json").json()
    operation = schema["paths"]["/transcripts/statistics"]["post"]
    assert operation["tags"] == ["Transcripts"]
    assert operation["summary"]
    assert operation["description"]
    assert "422" in operation["responses"]
    models = schema["components"]["schemas"]
    request = models["TranscriptStatisticsRequest"]
    assert request["required"] == ["text"]
    assert request["properties"]["text"]["type"] == "string"
    assert request["properties"]["text"]["maxLength"] == 10_000
    response = models["TranscriptStatisticsResponse"]
    assert set(response["required"]) == {
        "character_count", "word_count", "unique_word_count"
    }
    for field in response["properties"].values():
        assert field["type"] == "integer"
        assert field["minimum"] == 0
        assert field["description"]


def test_statistics_is_the_only_added_route():
    paths = app.openapi()["paths"]
    assert set(paths) == {"/", "/transcripts/statistics"}
