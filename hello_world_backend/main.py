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
    "/g1/test",
    summary="G1 test endpoint",
    description='Returns {"version":"g1","status":"ok"} for a simple connectivity/version test.',
    tags=["g1"],
)
def g1_test() -> dict:
    """Return a minimal JSON payload for the /g1/test endpoint."""
    return {"version": "g1", "status": "ok"}
