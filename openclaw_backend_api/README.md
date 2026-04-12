# openclaw_backend_api (FastAPI)

## Overview
`openclaw_backend_api` is the FastAPI backend service for the OpenClaw voice assistant platform. The long-term intent is to provide APIs for authentication, profiles, conversation history, analytics, and OpenClaw engine integration. In the current repo state, it contains a minimal FastAPI app with CORS and a health endpoint.

The platform preview for this container is expected to be available on port 3001.

## Endpoints (current)
- `GET /`: Health check
- `GET /docs`: Swagger UI
- `GET /openapi.json`: OpenAPI schema

## Local setup and run
### Prerequisites
- Python 3

### Install
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Run
```bash
uvicorn src.api.main:app --host 0.0.0.0 --port 3001 --reload
```

## OpenAPI export
```bash
python -m src.api.generate_openapi
```

Outputs `interfaces/openapi.json`.

## Configuration
No `.env` file or environment variables are currently required by this service.
