# MCC Backend

## Requirements

- Python 3.11+
- Docker Desktop (recommended for the PostgreSQL development database)

## Run with Docker Compose

From the repository root:

```bash
cp .env.example .env
# Edit .env and set a unique POSTGRES_PASSWORD.
docker compose up --build
```

The API is available at:

- OpenAPI UI: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/api/v1/health

The health endpoint checks both the API process and a real PostgreSQL query. It returns HTTP 503 if the database is unavailable.

## Local Python development

Start PostgreSQL with Docker Compose, then in another terminal:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
export MCC_DATABASE_HOST=localhost
export MCC_DATABASE_USER=mcc
export MCC_DATABASE_NAME=mcc
export MCC_DATABASE_PASSWORD='the same password configured in the repository root .env'
uvicorn app.main:app --reload
```

Run tests with:

```bash
pytest
```

## Database migrations

Alembic is configured in `alembic.ini`; migration scripts live in `migrations/versions`.

Run migrations from the `backend` directory with the same database environment variables as the API:

```bash
alembic upgrade head
```

Create a migration after changing SQLAlchemy models:

```bash
alembic revision --autogenerate -m "describe the schema change"
```

Always review generated migration scripts before applying them. Do not edit an already-applied migration; create a new migration instead.

The initial baseline migration creates Alembic's version tracking table. Domain tables will be added in subsequent reviewed migrations.

## Current scope

This stage establishes SQLAlchemy connectivity, database sessions, and Alembic migrations. User accounts, Minecraft identities, RBAC, audit-domain models, and production deployment hardening are not implemented yet.
