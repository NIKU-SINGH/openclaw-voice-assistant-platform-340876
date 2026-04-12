# OpenClaw Voice Assistant Platform (Backend Workspace)

This workspace contains the backend API container for the OpenClaw Voice Assistant Platform.

The backend is currently a minimal FastAPI application with a health-check endpoint and CORS enabled for all origins. It also includes a script to generate an OpenAPI JSON schema file from the running app.

## Repository layout

The backend container lives under:

- `openclaw_backend_api/`: FastAPI backend container
  - `requirements.txt`: Python dependencies
  - `src/api/main.py`: FastAPI application entry point
  - `src/api/generate_openapi.py`: Script to generate an OpenAPI schema JSON file

## Backend API container (openclaw_backend_api)

### What is implemented

The current API surface is intentionally minimal:

- `GET /`: returns `{"message": "Healthy"}`

CORS middleware is enabled with permissive defaults (`allow_origins=["*"]`, `allow_methods=["*"]`, etc.) to support local development and cross-origin clients.

### Run locally

From this workspace root:

1. Create and activate a virtual environment (recommended).
2. Install dependencies.
3. Start the API with Uvicorn.

Example commands:

```bash
cd openclaw_backend_api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --reload
```

Then open:

- Health check: `http://localhost:8000/`
- Swagger UI (FastAPI default): `http://localhost:8000/docs`
- OpenAPI JSON (FastAPI default): `http://localhost:8000/openapi.json`

### Generate OpenAPI schema file

The script `src/api/generate_openapi.py` writes an OpenAPI schema to `openclaw_backend_api/interfaces/openapi.json`.

Run:

```bash
cd openclaw_backend_api
python -m src.api.generate_openapi
```

This will create (or overwrite):

- `openclaw_backend_api/interfaces/openapi.json`

## Configuration

No `.env` file or environment variables are currently defined in this workspace.

Task completed: Added an accurate backend workspace README based on the current FastAPI code.
