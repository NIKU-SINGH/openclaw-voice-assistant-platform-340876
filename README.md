# OpenClaw Voice Assistant Platform — Backend API Workspace

This workspace contains the **FastAPI** backend for the OpenClaw voice assistant platform. At the moment, the implemented API is a minimal service with CORS enabled and a health-check endpoint, plus a helper script to generate an OpenAPI JSON file from the app.

## What is in this workspace

The backend code lives under `openclaw_backend_api/src/api/`:

- `src/api/main.py` defines the FastAPI app, CORS middleware, and a basic `GET /` endpoint.
- `src/api/generate_openapi.py` imports the app and writes its OpenAPI schema to `interfaces/openapi.json`.

## Requirements

Python dependencies are pinned in:

- `openclaw_backend_api/requirements.txt`

Notable dependencies include `fastapi` and `uvicorn`.

## Running the API (development)

From this workspace root:

```bash
cd openclaw_backend_api
python -m pip install -r requirements.txt
python -m uvicorn src.api.main:app --host 0.0.0.0 --port 3001 --reload
```

After starting, verify the service:

- Health check: `GET http://localhost:3001/` returns `{"message":"Healthy"}`.

CORS is configured to allow all origins, methods, and headers.

## OpenAPI schema generation

The repository includes a small utility that generates OpenAPI JSON from the FastAPI app:

```bash
cd openclaw_backend_api
python src/api/generate_openapi.py
```

This writes:

- `openclaw_backend_api/interfaces/openapi.json`

## Ports

In this repository’s preview environment, the backend is expected to be reachable on **port 3001**.
