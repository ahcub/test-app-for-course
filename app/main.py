from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(
    title="FastAPI Prometheus App",
    description="A simple FastAPI application with Prometheus metrics integration",
    version="0.1.0",
)

Instrumentator().instrument(app).expose(app)


@app.get("/")
async def root():
    return {
        "message": "Welcome to FastAPI Prometheus App",
        "endpoints": {
            "health": "/health",
            "metrics": "/metrics",
            "docs": "/docs",
        },
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "fastapi-prometheus-app",
    }


@app.get("/api/items/{item_id}")
async def read_item(item_id: int, q: str | None = None):
    return {
        "item_id": item_id,
        "q": q,
    }

