# hello_world_backend

Minimal FastAPI backend.

## Run

From the repository root:

```bash
python -m pip install fastapi uvicorn
uvicorn hello_world_backend.main:app --reload --port 8000
```

## Endpoints

- `GET /hello` → `{"message":"Hello, World!"}`
- `GET /f1/test` → `{"version":"f1","status":"ok"}`
- `GET /g1/test` → `{"version":"g1","status":"ok"}`
