from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

from app.api import health as health_module
from app.main import app

client = TestClient(app)


def test_root_returns_api_metadata() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["version"] == "0.1.0"


def test_health_endpoint_reports_database_ok(monkeypatch) -> None:
    monkeypatch.setattr(health_module, "check_database", lambda: None)

    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["database"] == "ok"


def test_health_endpoint_reports_database_unavailable(monkeypatch) -> None:
    def fail_database_check() -> None:
        raise OperationalError(
            "SELECT 1",
            {},
            Exception("database unavailable"),
        )

    monkeypatch.setattr(
        health_module,
        "check_database",
        fail_database_check,
    )

    response = client.get("/api/v1/health")

    assert response.status_code == 503
    assert response.json()["detail"]["database"] == "unavailable"