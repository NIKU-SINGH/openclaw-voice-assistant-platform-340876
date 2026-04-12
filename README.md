# OpenClaw Backend API (FastAPI)

## Overview
This workspace contains the `openclaw_backend_api` container, which currently exposes a minimal FastAPI service with CORS enabled and a health check endpoint. It is intended to be the backend API for the OpenClaw voice assistant platform.

The FastAPI app is defined in `openclaw_backend_api/src/api/main.py`.

## Repository layout
## Key paths
- `openclaw_backend_api/requirements.txt`: Python dependencies.
- `openclaw_backend_api/src/api/main.py`: FastAPI app entrypoint (exports `app`).
- `openclaw_backend_api/src/api/generate_openapi.py`: Utility script to write the OpenAPI schema to `interfaces/openapi.json`.

## Local development setup
## Prerequisites
- Python 3.x

## Install dependencies
From this workspace root:

```bash
cd openclaw_backend_api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the API locally (uvicorn)
From `openclaw_backend_api/`:

```bash
uvicorn src.api.main:app --host 0.0.0.0 --port 3001 --reload
```

## Verify it is running
- Health check: `GET /` should return `{"message":"Healthy"}`.

If you run it on port `3001`, you can typically verify with:

```bash
curl http://localhost:3001/
```

## Environment variables
At the moment, the backend source code in this workspace does not read any environment variables. If you add DB connectivity or auth later, document new variables here.

## OpenAPI generation
The `generate_openapi.py` script imports the FastAPI app and writes the schema to `interfaces/openapi.json`.

From `openclaw_backend_api/`:

```bash
python -m src.api.generate_openapi
```

This will create (or update):
- `openclaw_backend_api/interfaces/openapi.json`

## Running in the Kavia preview system
This project is typically previewed with the backend exposed on port `3001`.

Start the backend using the same command as local development:

```bash
cd openclaw_backend_api
uvicorn src.api.main:app --host 0.0.0.0 --port 3001 --reload
```

Then use the Kavia preview for the backend service at port `3001`.
