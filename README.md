# OpenClaw Voice Assistant Platform (Backend API)

This repository contains the **backend API** service for the OpenClaw Voice Assistant Platform.

## High-level system architecture (all repos)

The diagram below is intentionally high-level and shared across the frontend, backend, and database repositories. It shows how the client applications communicate with the backend over REST and WebSocket, how the backend persists data in PostgreSQL, and where the OpenClaw voice/agent engine integrates at a conceptual level.

```mermaid
flowchart LR
  user["User"] --> client["Frontend clients\n(openclaw_frontend_client)\nMobile (React Native) and Web (React Native Web)"]

  client <-->|"REST (HTTP)\nAuth, profiles, history, settings"| api["Backend API\n(openclaw_backend_api)\nFastAPI (Uvicorn)"]
  client <-->|"WebSocket\nReal-time/streaming"| api

  api <-->|"SQL\nRead/write application data"| db["PostgreSQL database\n(database container)"]

  api <-->|"In-process integration\nvoice/agent orchestration"| openclaw["OpenClaw voice/agent engine\n(STT/intent/tools/TTS orchestration)"]
```

## Code pointers (backend)

The backend entrypoint and current API surface are defined in:

- `openclaw_backend_api/src/api/main.py` (FastAPI app; includes a basic health check endpoint)
- `openclaw_backend_api/src/api/generate_openapi.py` (generates `interfaces/openapi.json` from the FastAPI app)

