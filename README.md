# OpenClaw Voice Assistant Platform — Backend API (FastAPI)

## Overview
This workspace contains the **FastAPI** backend API for the OpenClaw Voice Assistant Platform. In the current codebase, the API provides a simple health check endpoint and is configured with permissive CORS settings to support local and hosted frontend development.

The FastAPI application entry point is implemented in `openclaw_backend_api/src/api/main.py`.

## Repository layout
## Key paths
- `openclaw_backend_api/requirements.txt`: Python dependencies
- `openclaw_backend_api/.env`: Local development defaults (port, CORS, URLs)
- `openclaw_backend_api/src/api/main.py`: FastAPI app instance and routes
- `openclaw_backend_api/src/api/generate_openapi.py`: Utility to write OpenAPI schema to `interfaces/openapi.json`

## Prerequisites
## System requirements
- Python 3.11+ recommended
- `pip`

## Setup (local development)
1. Change into the backend API container directory:
   ```bash
   cd openclaw_backend_api
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration
This repo includes a checked-in `.env` file at `openclaw_backend_api/.env`. It defines the default development port and several CORS/URL settings, including:

- `PORT=3001`
- `UVICORN_HOST=0.0.0.0`
- `ALLOWED_ORIGINS=...`
- `WS_URL=...`

If you need to override settings, edit `.env` or export environment variables before starting the server.

## Run the API
Run Uvicorn and point it at the `app` object defined in `src/api/main.py`:

```bash
cd openclaw_backend_api
uvicorn src.api.main:app --host 0.0.0.0 --port 3001 --reload
```

## Verify the API is running
The API currently exposes a root health check route:

- `GET /` returns `{"message":"Healthy"}`

Example:
```bash
curl http://localhost:3001/
```

## OpenAPI / Swagger
FastAPI automatically serves OpenAPI/Swagger when running.

You can also generate a static OpenAPI JSON file via:
```bash
cd openclaw_backend_api
python -m src.api.generate_openapi
```

This writes:
- `openclaw_backend_api/interfaces/openapi.json`

## Development notes
## CORS
CORS middleware is configured in `src/api/main.py` and currently allows all origins/methods/headers. If you need stricter CORS in production, adjust those values in code and align with `.env` values such as `ALLOWED_ORIGINS`.

## Linting and tests
`requirements.txt` includes `flake8` and `pytest`, but there are no repository-provided test files in this workspace at the moment.

You can still run:
```bash
cd openclaw_backend_api
flake8
pytest
```

## Ports
- API (Uvicorn): `3001` (see `openclaw_backend_api/.env`)
"""
