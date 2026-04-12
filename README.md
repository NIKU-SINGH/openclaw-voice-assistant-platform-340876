# OpenClaw Voice Assistant Platform — Backend API (openclaw_backend_api)

## Overview

This workspace contains the FastAPI backend for the OpenClaw voice assistant platform. It is responsible for exposing HTTP APIs (and, as the platform expands, WebSocket streaming) used by the mobile/web client.

At the moment, the implemented API surface is minimal (a health check endpoint), but the repository is structured to grow into authentication, user profiles, conversation history, settings, and analytics/logs.

## Key Features (planned platform responsibilities)

The backend container is intended to cover the following platform features:

- Wake word / push-to-talk orchestration
- Speech-to-text (STT) integration
- Intent routing
- Tool/plugin system integration
- Text-to-speech (TTS) integration
- Conversation history
- Settings
- Optional offline mode support (where applicable)
- Authentication and user profiles
- Logs and analytics

## Local Development

### Prerequisites

- Python 3.10+ (recommended)
- pip

### Install dependencies

From this workspace directory:

```bash
cd openclaw_backend_api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Run the API locally

The API entrypoint is `src/api/main.py` and defines a FastAPI app called `app`.

Run it with Uvicorn on port **3001**:

```bash
cd openclaw_backend_api
uvicorn src.api.main:app --host 0.0.0.0 --port 3001 --reload
```

### Ports

- Backend API: `http://localhost:3001`

### Verify it is running

Health check:

```bash
curl http://localhost:3001/
```

Expected response:

```json
{"message":"Healthy"}
```

## API Surface (current)

### `GET /`

Returns a simple health indicator.

## OpenAPI

FastAPI serves OpenAPI automatically when running under Uvicorn. By default you can use:

- OpenAPI JSON: `http://localhost:3001/openapi.json`
- Swagger UI: `http://localhost:3001/docs`
- ReDoc: `http://localhost:3001/redoc`

This workspace also includes `src/api/generate_openapi.py`, which can be used to generate an OpenAPI schema file (see the script for details).

## Repository Layout

- `openclaw_backend_api/requirements.txt`: Python dependencies
- `openclaw_backend_api/src/api/main.py`: FastAPI application and routes
- `openclaw_backend_api/src/api/generate_openapi.py`: helper to generate OpenAPI schema output

## Notes

This README documents what is currently present in the repository plus the container responsibilities described by the platform work item. As additional endpoints (auth, conversation history, WebSocket streaming) are implemented, this README should be updated to reflect the actual routes and environment variables.
