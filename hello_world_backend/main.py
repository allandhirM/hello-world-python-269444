"""
Minimal FastAPI application entrypoint for the hello_world_backend service.
"""

from fastapi import FastAPI

app = FastAPI(
    title="hello_world_backend",
    description="Minimal FastAPI backend for the Hello World project.",
    version="1.0.0",
)

# PUBLIC_INTERFACE
@app.get(
    "/hello",
    summary="Hello World",
    description="Returns a minimal Hello World payload.",
    tags=["hello"],
)
def hello() -> dict:
    """Return a Hello World JSON payload."""
    return {"message": "Hello, World!"}


# PUBLIC_INTERFACE
@app.get(
    "/f1/test",
    summary="F1 test endpoint",
    description='Returns {"version":"f1","status":"ok"} for a simple connectivity/version test.',
    tags=["f1"],
)
def f1_test() -> dict:
    """Return a minimal JSON payload for the /f1/test endpoint."""
    return {"version": "f1", "status": "ok"}


# PUBLIC_INTERFACE
@app.get(
    "/t1/test",
    summary="T1 test endpoint",
    description='Returns {"version":"t1","status":"ok"} for a simple connectivity/version test.',
    tags=["t1"],
)
def t1_test() -> dict:
    """Return a minimal JSON payload for the /t1/test endpoint."""
    return {"version": "t1", "status": "ok"}
