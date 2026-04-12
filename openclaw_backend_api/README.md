# openclaw_backend_api (FastAPI Backend)

This container provides the backend API for the OpenClaw Voice Assistant Platform.

At the current stage, the backend is a minimal FastAPI application intended as a starting point. It exposes a single health-check endpoint and includes a utility script to generate an OpenAPI schema file.

## What is implemented

### HTTP API

The FastAPI app is defined in `src/api/main.py` and currently exposes:

- `GET /`: returns `{"message": "Healthy"}`

### CORS

CORS middleware is enabled with permissive development defaults:

- `allow_origins = ["*"]`
- `allow_credentials = True`
- `allow_methods = ["*"]`
- `allow_headers = ["*"]`

This supports local/mobile/web development without additional configuration, but should be restricted for production.

### OpenAPI schema generation

The script `src/api/generate_openapi.py` imports the FastAPI `app`, generates its OpenAPI schema, and writes it to:

- `interfaces/openapi.json`

## Local development

### Requirements

- Python 3.x
- Virtual environment tooling (recommended)

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the API

```bash
uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --reload
```

### Generate `interfaces/openapi.json`

```bash
python -m src.api.generate_openapi
```

## Project structure

- `requirements.txt`: Python dependencies
- `src/api/main.py`: FastAPI app entry point
- `src/api/generate_openapi.py`: Generates OpenAPI schema file
- `interfaces/`: Generated API interface artifacts (created by the generator script)

## Configuration

No `.env` file or environment variables are currently defined for this container.

Task completed: Added a container README describing the current backend implementation and usage.
