```mermaid
flowchart LR
  dev["Developer"] -->|runs| uvicorn["Uvicorn process"]
  client["HTTP client"] -->|GET /| uvicorn

  subgraph repo["openclaw-voice-assistant-platform-340876"]
    subgraph api_repo["openclaw_backend_api"]
      main_py["src/api/main.py<br/>FastAPI app + CORS + GET / health check"]
      gen_py["src/api/generate_openapi.py<br/>Writes OpenAPI schema JSON"]
      openapi_file["interfaces/openapi.json<br/>Generated artifact"]
    end
  end

  uvicorn -->|imports app| main_py
  gen_py -->|imports app.openapi()| main_py
  gen_py -->|writes| openapi_file
  client -->|receives {message: Healthy}| uvicorn
```
