"""Regression tests for explicit and import-safe OpenAPI export."""

import json
import os
from pathlib import Path
import subprocess
import sys

from fastapi.testclient import TestClient
import pytest

from src.api.generate_openapi import write_openapi_schema
from src.api.main import app


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def _run_python(arguments, cwd):
    """Run a fresh interpreter with the isolated application importable."""
    environment = os.environ.copy()
    environment["PYTHONPATH"] = str(PROJECT_ROOT)
    return subprocess.run(
        [sys.executable, *arguments], cwd=cwd, env=environment,
        check=True, capture_output=True, text=True, timeout=30,
    )


def test_nested_destination_and_exact_schema(tmp_path):
    """Export creates parents and preserves the schema and formatting."""
    destination = tmp_path / "nested" / "interfaces" / "schema.json"
    assert write_openapi_schema(destination) == destination
    content = destination.read_text(encoding="utf-8")
    assert content == json.dumps(app.openapi(), indent=2) + "\n"
    assert json.loads(content) == app.openapi()
    assert "get" in json.loads(content)["paths"]["/"]


def test_overwrite(tmp_path):
    """Repeated exports replace old content rather than appending."""
    destination = tmp_path / "schema.json"
    destination.write_text("old", encoding="utf-8")
    write_openapi_schema(destination)
    first = destination.read_bytes()
    write_openapi_schema(destination)
    assert destination.read_bytes() == first
    assert json.loads(first) == app.openapi()


def test_relative_path(tmp_path, monkeypatch):
    """Relative paths resolve in the caller's current directory."""
    monkeypatch.chdir(tmp_path)
    destination = Path("nested/schema.json")
    assert write_openapi_schema(destination) == destination
    assert json.loads(destination.read_text(encoding="utf-8")) == app.openapi()


def test_explicit_utf8(tmp_path, monkeypatch):
    """Export opens its destination with explicit UTF-8 encoding."""
    original_open = Path.open
    encodings = []

    def recording_open(path, *args, **kwargs):
        encodings.append(kwargs.get("encoding"))
        return original_open(path, *args, **kwargs)

    monkeypatch.setattr(Path, "open", recording_open)
    write_openapi_schema(tmp_path / "schema.json")
    assert encodings == ["utf-8"]


def test_import_has_no_write_side_effect(tmp_path):
    """Fresh import is guarded against directory creation and file writes."""
    _run_python(["-c", """
import builtins
import os
from pathlib import Path

original_open = builtins.open
original_path_open = Path.open

def guarded_open(file, mode="r", *args, **kwargs):
    if any(flag in mode for flag in "wax+"):
        raise AssertionError("import attempted a file write")
    return original_open(file, mode, *args, **kwargs)

def guarded_path_open(path, mode="r", *args, **kwargs):
    if any(flag in mode for flag in "wax+"):
        raise AssertionError("import attempted a file write")
    return original_path_open(path, mode, *args, **kwargs)

def forbid_write(*args, **kwargs):
    raise AssertionError("import attempted a filesystem write")

builtins.open = guarded_open
Path.open = guarded_path_open
Path.mkdir = forbid_write
os.makedirs = forbid_write
import src.api.generate_openapi
"""], tmp_path)
    assert list(tmp_path.iterdir()) == []


@pytest.mark.parametrize("invocation", ["script", "module"])
def test_direct_invocation(tmp_path, invocation):
    """Original script and module commands export to the default cwd path."""
    arguments = (
        [str(PROJECT_ROOT / "src/api/generate_openapi.py")]
        if invocation == "script" else ["-m", "src.api.generate_openapi"]
    )
    _run_python(arguments, tmp_path)
    destination = tmp_path / "interfaces/openapi.json"
    assert json.loads(destination.read_text(encoding="utf-8")) == app.openapi()
    assert destination.read_bytes().endswith(b"\n")


def test_parent_file_error_propagates(tmp_path):
    """Filesystem errors propagate without changing a blocking file."""
    parent = tmp_path / "blocked"
    parent.write_text("preserve", encoding="utf-8")
    with pytest.raises(FileExistsError):
        write_openapi_schema(parent / "schema.json")
    assert parent.read_text(encoding="utf-8") == "preserve"


def test_health_unchanged():
    """Export leaves the baseline health endpoint unchanged."""
    with TestClient(app) as client:
        response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Healthy"}
