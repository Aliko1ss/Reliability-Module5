import pytest
from fastapi.testclient import TestClient
from app import main

@pytest.fixture
def client(tmp_path, monkeypatch):
    test_file = tmp_path / "orders.json"
    monkeypatch.setattr(main, "DATA_FILE", test_file)
    return TestClient(main.app)

def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_create_order(client):
    response = client.post("/orders", json={
        "customer": "Ali",
        "product": "Laptop",
        "quantity": 2
    })
    assert response.status_code == 201

def test_invalid_order(client):
    response = client.post("/orders", json={
        "customer": "Ali",
        "product": "Laptop",
        "quantity": -1
    })
    assert response.status_code == 422

def test_missing_order(client):
    response = client.get("/orders/999")
    assert response.status_code == 404


