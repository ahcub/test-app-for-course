#!/bin/bash
# Quick start script for the FastAPI Prometheus application

echo "Starting FastAPI Prometheus App..."
echo "Server will be available at: http://127.0.0.1:8000"
echo ""
echo "Available endpoints:"
echo "  - Root:        http://127.0.0.1:8000/"
echo "  - Health:      http://127.0.0.1:8000/health"
echo "  - Metrics:     http://127.0.0.1:8000/metrics"
echo "  - API Docs:    http://127.0.0.1:8000/docs"
echo ""
echo "Press CTRL+C to stop the server"
echo ""

uv run uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

