"""Export the application's OpenAPI schema without import-time file writes."""

import json
from pathlib import Path

from src.api.main import app


# PUBLIC_INTERFACE
def write_openapi_schema(output_path: Path) -> Path:
    """Write the app schema to output_path and return that destination.

    Parent directories are created as needed. JSON is UTF-8 encoded, indented
    by two spaces, and terminated by a newline. Filesystem errors propagate
    to the caller rather than reporting a successful export.
    """
    openapi_schema = app.openapi()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as output_file:
        json.dump(openapi_schema, output_file, indent=2)
        output_file.write("\n")
    return output_path


if __name__ == "__main__":
    write_openapi_schema(Path("interfaces") / "openapi.json")
