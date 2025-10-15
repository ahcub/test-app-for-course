# FastAPI Prometheus App

A simple REST API built with FastAPI and integrated with Prometheus metrics for monitoring.

## Features

- **FastAPI Framework**: Modern, fast web framework for building APIs
- **Prometheus Metrics**: Automatic HTTP request metrics (count, duration, status codes)
- **Health Check Endpoint**: Monitor application health
- **Interactive API Documentation**: Auto-generated Swagger UI and ReDoc

## Prerequisites

- Python 3.11 or higher
- [uv](https://github.com/astral-sh/uv) package manager

### Installing uv

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Setup

1. **Install dependencies**:
   ```bash
   uv sync
   ```

2. **Run the application**:

   **Option A - Using the run script**:
   ```bash
   ./run.sh
   ```

   **Option B - Using uvicorn directly**:
   ```bash
   uv run uvicorn app.main:app --reload
   ```

   The application will start on `http://localhost:8000`

## Available Endpoints

- **Root**: `GET /` - Welcome message with available endpoints
- **Health Check**: `GET /health` - Application health status
- **Metrics**: `GET /metrics` - Prometheus metrics endpoint
- **Sample API**: `GET /api/items/{item_id}` - Example API endpoint
- **API Documentation**: 
  - Swagger UI: `http://localhost:8000/docs`
  - ReDoc: `http://localhost:8000/redoc`

## Testing the Application

### Health Check
```bash
curl http://localhost:8000/health
```

### Prometheus Metrics
```bash
curl http://localhost:8000/metrics
```

### Sample API Call
```bash
curl http://localhost:8000/api/items/42?q=test
```

## Metrics

The application exposes the following Prometheus metrics at `/metrics`:

- **HTTP Request Count**: Total number of HTTP requests
- **HTTP Request Duration**: Histogram of request processing times
- **HTTP Requests In Progress**: Current number of requests being processed
- **HTTP Response Status Codes**: Count of responses by status code

## Development

### Running with Custom Host/Port
```bash
uv run uvicorn app.main:app --host 0.0.0.0 --port 8080
```

### Running Tests
```bash
uv run pytest tests/ -v
```

The test suite includes:
- Root endpoint test
- Health check endpoint test
- API endpoint tests with and without query parameters
- Metrics endpoint validation

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   └── main.py          # Main application file
├── tests/
│   ├── __init__.py
│   └── test_main.py     # Test suite
├── pyproject.toml       # Project configuration and dependencies
├── run.sh               # Quick start script
├── .gitignore
└── README.md
```

## Dependencies

- **fastapi**: Web framework
- **uvicorn**: ASGI server
- **prometheus-fastapi-instrumentator**: Prometheus metrics integration

