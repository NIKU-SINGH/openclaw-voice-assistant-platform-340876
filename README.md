# OpenClaw Voice Assistant Platform - Backend API (openclaw_backend_api)

This workspace contains the FastAPI backend API for the OpenClaw voice assistant platform. The API currently exposes a simple health endpoint and is structured to grow into authentication, user profiles, conversation history, and analytics endpoints.

## What is in this workspace

The backend API implementation lives under `openclaw_backend_api/`:

- `openclaw_backend_api/src/api/main.py` defines the FastAPI app, configures permissive CORS, and exposes a health check route.
- `openclaw_backend_api/src/api/generate_openapi.py` generates an OpenAPI schema JSON file into `openclaw_backend_api/interfaces/openapi.json`.
- `openclaw_backend_api/requirements.txt` pins Python dependencies (FastAPI, Uvicorn, pytest, etc).

## Prerequisites

You need:

- Python 3.10+ (any reasonably recent Python 3 should work with the pinned dependencies)
- pip

## Setup

From the workspace root (`openclaw-voice-assistant-platform-340876/`), create and activate a virtual environment, then install dependencies:

```bash
cd openclaw_backend_api
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run the API (development)

Start the server with Uvicorn (typical local development command):

```bash
cd openclaw_backend_api
source venv/bin/activate
uvicorn src.api.main:app --host 0.0.0.0 --port 3001 --reload
```

Once running:

- Health check: `GET http://localhost:3001/`
- Interactive docs (FastAPI default): `http://localhost:3001/docs`
- OpenAPI JSON (FastAPI default): `http://localhost:3001/openapi.json`

Note: The port shown above (3001) matches the project preview convention described in the work item.

## Generate OpenAPI schema file

This workspace includes a helper script that writes the OpenAPI schema to `openclaw_backend_api/interfaces/openapi.json`:

```bash
cd openclaw_backend_api
source venv/bin/activate
python -m src.api.generate_openapi
```

This is useful when you want a checked-in OpenAPI artifact for downstream tooling. The API will still serve `/openapi.json` at runtime.

## Environment variables

No `.env` variables are currently defined for this container. The code currently does not read configuration from environment variables.

## Notes on CORS

The FastAPI app currently configures CORS to allow all origins, methods, and headers. This is convenient for development but should be restricted for production deployments.

## Tests

`pytest` is included in `requirements.txt`. If/when tests are added, they can be run with:

```bash
cd openclaw_backend_api
source venv/bin/activate
pytest
```
