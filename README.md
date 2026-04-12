# OpenClaw Voice Assistant Platform — Backend API Workspace

## Overview
This workspace contains the **FastAPI backend API** for the OpenClaw voice assistant platform. The backend currently exposes a minimal health check endpoint and includes a utility script to generate an OpenAPI schema JSON file.

The API implementation lives under `openclaw_backend_api/src/api/`.

## Repository Layout
## Key Paths
The backend workspace is structured as follows:

- `openclaw_backend_api/requirements.txt`: Python dependencies for the backend.
- `openclaw_backend_api/src/api/main.py`: FastAPI application entry point.
- `openclaw_backend_api/src/api/generate_openapi.py`: Script to export the OpenAPI schema to `interfaces/openapi.json`.

## Running the API (local development)
### Prerequisites
You need Python installed (a virtual environment is recommended).

### Install dependencies
From the workspace root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r openclaw_backend_api/requirements.txt
```

### Start the server
The codebase depends on `uvicorn` (present in `requirements.txt`). Run from the workspace root:

```bash
uvicorn openclaw_backend_api.src.api.main:app --reload --host 0.0.0.0 --port 8000
```

## API Endpoints (current)
### Health check
The API currently exposes a single endpoint:

- `GET /` returns `{"message": "Healthy"}`

This is implemented in `openclaw_backend_api/src/api/main.py`.

## CORS Behavior (current)
The FastAPI app installs `CORSMiddleware` with permissive settings:

- `allow_origins=["*"]`
- `allow_methods=["*"]`
- `allow_headers=["*"]`
- `allow_credentials=True`

This is configured in `openclaw_backend_api/src/api/main.py`.

## OpenAPI Schema Export
A script exists to generate a static OpenAPI document:

```bash
python openclaw_backend_api/src/api/generate_openapi.py
```

This writes the file to:

- `openclaw_backend_api/src/api/interfaces/openapi.json`

## Notes
This workspace README documents what is currently implemented in the repository. The broader product goals (authentication, profiles, conversation history, STT/TTS, intent routing, plugins/tools, logs/analytics) are not yet reflected in the existing backend code under `src/api/`.
