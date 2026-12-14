# MCC Backend

## Requirements
Python 3.11+ and Docker Desktop for PostgreSQL.

## Local API development
From the repository root:
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs. Health check: http://127.0.0.1:8000/api/v1/health.

Run tests with `pytest`.

## Docker Compose
```bash
cp .env.example .env
# Change POSTGRES_PASSWORD before any shared deployment.
docker compose up --build
```

The API currently exposes metadata and a process-level health check only. Compose provisions PostgreSQL, but database connectivity, migrations, authentication, and domain APIs are not implemented yet. This scaffold is not production-ready.
