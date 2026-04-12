# OpenClaw Voice Assistant Platform - Backend API Workspace

This repository contains the **OpenClaw Backend API** container. It provides a FastAPI service intended to expose REST APIs (and potentially WebSocket streaming) for a Siri-like voice assistant experience, including health checks and future expansion for authentication, user profiles, conversations, and analytics.

## Architecture (Mermaid)

The diagram below shows how the backend API container interacts with the frontend client and the database in a typical local development setup. The backend exposes HTTP endpoints for the client and connects to PostgreSQL for persistence.

```mermaid
flowchart LR
  user["User"] --> client["Frontend client (web or mobile)"]

  subgraph backend_ws["Backend workspace"]
    api["FastAPI backend API (Uvicorn :3001)"]
  end

  subgraph db_ws["Database workspace (external repo)"]
    pg["PostgreSQL (:5000)"]
    viz["DB visualizer (Express :3000, external)"]
  end

  client -->|"HTTP requests"| api
  api -->|"SQL over TCP"| pg
  viz -->|"SQL over TCP"| pg
```

## Container

The backend service code lives in:

- `openclaw_backend_api/`

## Local development

### Prerequisites

- Python 3.11+ (recommended)
- `pip` / `venv`

### Install dependencies

From this repo root:

```bash
cd openclaw_backend_api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Run the API (development)

This codebase currently defines a basic FastAPI app with CORS enabled and a simple health endpoint.

From `openclaw_backend_api/`:

```bash
uvicorn src.api.main:app --host 0.0.0.0 --port 3001 --reload
```

### Verify the API

- Health check: `GET http://localhost:3001/` should return `{\"message\":\"Healthy\"}`

## Environment variables

No `.env` file is currently defined for this container in the repository. If you add configuration later, the typical FastAPI patterns are:

- Use `python-dotenv` (already included in `requirements.txt`) to load `.env` in application startup.
- Document any new variables in this README under this section.

## Ports

- Expected preview/dev port: `3001` (FastAPI / Uvicorn)

## Repository layout (high level)

- `openclaw_backend_api/src/api/main.py`: FastAPI application definition and health check route
- `openclaw_backend_api/src/api/generate_openapi.py`: OpenAPI schema generation helper
- `openclaw_backend_api/requirements.txt`: Python dependencies
