"""Focused classifier and HTTP contract regression tests."""

import socket
import subprocess
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient

from src.api.intent_classification import classify_intent
from src.api.main import app

client = TestClient(app)

CASES = [
    ("help", "help"),
    ("stop", "stop"),
    ("cancel", "stop"),
    ("time", "time"),
    ("hello", "unknown"),
    ("", "unknown"),
    (" \t\n", "unknown"),
    ("TIME, Cancel! HELP?", "help"),
    ("time stop", "stop"),
    ("time cancel", "stop"),
    ("help stop", "help"),
    ("HeLp", "help"),
    ("STOP!", "stop"),
    ("CanCeL.", "stop"),
    ("What TIME is it?", "time"),
    ("helpful nonstop cancelled sometimes", "unknown"),
    ("help_stop", "unknown"),
    ("help2 timekeeper", "unknown"),
    ("help-stop", "help"),
    ("time\u2003cancel", "stop"),
    ("éhelp helpé", "unknown"),
    ("Straße café", "unknown"),
]


@pytest.mark.parametrize("text,expected", CASES)
def test_classifier(text, expected):
    assert classify_intent(text) == expected


@pytest.mark.parametrize("text,expected", CASES)
def test_route(text, expected):
    response = client.post("/commands/classify", json={"text": text})
    assert response.status_code == 200
    assert response.json() == {"intent": expected}


@pytest.mark.parametrize(
    "payload",
    [{}, {"text": None}, {"text": 1}, {"text": True},
     {"text": []}, {"text": {}}, {"text": "x" * 10_001}],
)
def test_invalid_input(payload):
    assert client.post("/commands/classify", json=payload).status_code == 422


def test_length_boundary():
    response = client.post("/commands/classify", json={"text": "x" * 10_000})
    assert response.status_code == 200
    assert response.json() == {"intent": "unknown"}


def test_no_external_effects():
    # Pure classification must never execute commands, write files, or network.
    with patch("builtins.open", side_effect=AssertionError("file access")), \
            patch.object(socket, "create_connection",
                         side_effect=AssertionError("network access")), \
            patch.object(subprocess, "Popen",
                         side_effect=AssertionError("command execution")):
        assert classify_intent("help cancel time") == "help"
        response = client.post("/commands/classify", json={"text": "stop"})
        assert response.status_code == 200
        assert response.json() == {"intent": "stop"}


def test_root_compatibility():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Healthy"}


def test_openapi_contract():
    schema = client.get("/openapi.json").json()
    operation = schema["paths"]["/commands/classify"]["post"]
    assert operation["tags"] == ["Commands"]
    assert operation["summary"]
    assert "No command is executed" in operation["description"]
    assert "422" in operation["responses"]
    models = schema["components"]["schemas"]
    request = models["IntentRequest"]
    assert request["required"] == ["text"]
    assert request["properties"]["text"]["maxLength"] == 10_000
    assert request["properties"]["text"]["description"]
    assert models["IntentResponse"]["properties"]["intent"]["enum"] == [
        "help", "stop", "time", "unknown",
    ]
