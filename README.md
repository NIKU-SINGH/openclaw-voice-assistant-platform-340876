# OpenClaw Voice Assistant Platform - Backend API (FastAPI)

This workspace contains the backend API service for the OpenClaw Voice Assistant Platform. The backend is implemented with FastAPI and currently exposes a simple health check endpoint.

## Repository layout

The backend service lives under:

- `openclaw_backend_api/` - FastAPI application (Python)

Key files:

- `openclaw_backend_api/src/api/main.py` - FastAPI app entrypoint
- `openclaw_backend_api/src/api/generate_openapi.py` - Script to generate an OpenAPI JSON document
- `openclaw_backend_api/requirements.txt` - Python dependencies

## Prerequisites

- Python 3.10+ (recommended)
- `pip` (or an equivalent Python package manager)
- (Optional) A virtual environment tool such as `venv`

## Setup

From this workspace root:

```bash
cd openclaw_backend_api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the API (development)

The FastAPI app is defined as `app` in `src/api/main.py`.

From `openclaw_backend_api/`:

```bash
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

Then verify the service:

- Health check: `GET http://localhost:8000/` should return `{"message":"Healthy"}`.
- Interactive docs (Swagger UI): `http://localhost:8000/docs`
- OpenAPI JSON: `http://localhost:8000/openapi.json`

## Generate OpenAPI file (offline artifact)

This repository includes a small helper script that writes the OpenAPI schema to `interfaces/openapi.json`.

From `openclaw_backend_api/`:

```bash
python -m src.api.generate_openapi
```

This creates (or updates):

- `openclaw_backend_api/interfaces/openapi.json`

## Development notes

The backend currently enables permissive CORS (`allow_origins=["*"]`) in `src/api/main.py`, which is convenient for local development. If you deploy this service, restrict CORS origins appropriately.

Task completed: Backend workspace README now documents how to install dependencies, run the FastAPI dev server, and generate an OpenAPI artifact.
