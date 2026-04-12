# OpenClaw Voice Assistant Platform — Backend API (FastAPI)

This workspace contains the **backend API** container for the OpenClaw Voice Assistant Platform. It is implemented using **FastAPI** and served with **Uvicorn**.

## Container location

The backend container root is:

- `openclaw_backend_api/`

The FastAPI application entrypoint is:

- `openclaw_backend_api/src/api/main.py` (exports `app`)

## Prerequisites

You will need:

- Python 3 (recommended: 3.11+)
- `pip`

## Install dependencies

From this workspace root:

```bash
cd openclaw_backend_api
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run the API (development)

This backend is intended to run on the preview port **3001**.

From `openclaw_backend_api/`:

```bash
source venv/bin/activate
uvicorn src.api.main:app --host 0.0.0.0 --port 3001 --reload
```

## Verify it is working

A simple health endpoint is implemented at `/`:

- `GET /` returns `{"message": "Healthy"}`

For example:

```bash
curl http://localhost:3001/
```

## CORS behavior

CORS is currently configured to allow all origins, methods, and headers in `src/api/main.py`. This is convenient for development, but it should be tightened for production.

## Repository structure

```text
openclaw_backend_api/
  requirements.txt
  src/
    api/
      __init__.py
      main.py
      generate_openapi.py
```
