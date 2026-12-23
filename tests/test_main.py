from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to DevOpsFlow Platform"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_info_endpoint():
    response = client.get("/info")

    assert response.status_code == 200
    assert response.json()["application"] == "DevOpsFlow Platform"


def test_metrics_endpoint():
    response = client.get("/metrics")

    assert response.status_code == 200
    assert "devopsflow_app_up 1" in response.text
