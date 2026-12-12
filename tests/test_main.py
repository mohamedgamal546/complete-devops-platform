from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["application"] == "complete-devops-platform"
    assert response.json()["version"] == "1.0.0"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_readiness_endpoint():
    response = client.get("/ready")

    assert response.status_code == 200
    assert response.json()["status"] == "ready"


def test_application_info():
    response = client.get("/api/v1/info")

    assert response.status_code == 200
    assert response.json()["framework"] == "FastAPI"
    assert response.json()["name"] == "complete-devops-platform"


def test_unknown_endpoint():
    response = client.get("/not-found")

    assert response.status_code == 404
