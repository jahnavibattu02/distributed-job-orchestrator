from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_about():
    response = client.get("/about")

    assert response.status_code == 200


def test_monitoring():
    response = client.get("/monitoring")

    assert response.status_code == 200


def test_invalid_task():
    response = client.post(
        "/tasks",
        json={
            "task_name": "",
            "payload": {}
        }
    )

    assert response.status_code == 422