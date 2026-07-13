from __future__ import annotations

from fastapi.testclient import TestClient

from backend.app.main import app


def test_health_endpoint():
    client = TestClient(app)

    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json()["status"] == "online"


def test_chat_endpoint():
    client = TestClient(app)

    response = client.post("/api/chat", json={"message": "calculate 2 + 4"})

    assert response.status_code == 200
    assert response.json()["reply"] == "2 + 4 = 6"

