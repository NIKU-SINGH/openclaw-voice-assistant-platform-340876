# OpenClaw Voice Assistant Platform — Backend API (openclaw_backend_api)

## Overview
This repository contains the backend API container for the OpenClaw voice assistant platform. It is implemented with FastAPI and currently exposes a simple health-check endpoint plus permissive CORS configuration. The API schema can be exported as an OpenAPI JSON document.

## Tech stack
The backend is built with Python and FastAPI, served using Uvicorn. Dependencies are pinned in `openclaw_backend_api/requirements.txt`.

## Local setup
### Prerequisites
You need Python installed (3.10+ recommended) and `pip`.

### Install dependencies
From this repo’s root folder:

```bash
cd openclaw_backend_api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the API
From `openclaw_backend_api/`:

```bash
uvicorn src.api.main:app --host 0.0.0.0 --port 3001 --reload
```

### Preview / verify
Once running, verify the service is up:

- Health check: `GET http://localhost:3001/`  
  Expected response: `{"message":"Healthy"}`

FastAPI also provides interactive docs while the server is running:

- Swagger UI: `http://localhost:3001/docs`
- ReDoc: `http://localhost:3001/redoc`

Note: In the Kavia preview environment, the backend preview is expected to be available on port **3001**.

## Generate OpenAPI schema file
The repository includes a small helper script that exports the OpenAPI schema to `interfaces/openapi.json`.

From `openclaw_backend_api/`:

```bash
python -m src.api.generate_openapi
```

This writes:
- `openclaw_backend_api/interfaces/openapi.json`

## Architecture overview
At the moment, the backend has a minimal architecture:

- `src/api/main.py` defines the `FastAPI()` application instance, registers `CORSMiddleware`, and provides the `GET /` health-check route.
- `src/api/generate_openapi.py` imports the app and calls `app.openapi()` to generate the OpenAPI schema, then writes it to `interfaces/openapi.json`.

As additional features (authentication, user profiles, conversation history, analytics, and OpenClaw integration) are implemented, they would typically be introduced as additional routers/modules under `src/api/` and mounted on the `app` in `main.py`.

## Configuration
No environment variables are currently required by the code in this repository.
