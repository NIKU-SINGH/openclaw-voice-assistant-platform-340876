# OpenClaw Voice Assistant Platform (Backend Workspace)

## Overview
This workspace contains the backend API for the OpenClaw voice assistant platform. The backend is implemented with FastAPI and currently exposes a basic health check endpoint and standard FastAPI OpenAPI docs.

The platform preview for this workspace is expected to be available on port 3001.

## Repository structure
This workspace primarily contains:
- `openclaw_backend_api/`: FastAPI application and dependencies.

## Current API behavior
In the current code state:
- CORS middleware is enabled with permissive defaults.
- `GET /` returns a health response: `{ "message": "Healthy" }`.

## Run locally
### Prerequisites
- Python 3

### Install dependencies
```bash
cd openclaw_backend_api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Start the API
```bash
uvicorn src.api.main:app --host 0.0.0.0 --port 3001 --reload
```

Then visit:
- `http://localhost:3001/` (health)
- `http://localhost:3001/docs` (Swagger UI)
- `http://localhost:3001/openapi.json` (OpenAPI JSON)

## Export OpenAPI schema to file
```bash
cd openclaw_backend_api
python -m src.api.generate_openapi
```

This writes `openclaw_backend_api/interfaces/openapi.json`.

## Configuration
No environment variables are currently required by the backend code in this workspace.
