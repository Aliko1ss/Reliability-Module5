
import pytest
from fastapi.testclient import TestClient

from app import main

client = TestClient(main.app)


@pytest.fixture(autouse=True)
def clean_orders(tmp_path, monkeypatch):
    test_file = tmp_path / "orders.json"
    monkeypatch.setattr(main, "DATA_FILE", test_file)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_order():
    response = client.post("/orders", json={
        "customer": "Ali",
        "product": "Laptop",
        "quantity": 2
    })

    assert response.status_code == 201
    assert response.json()["customer"] == "Ali"


def test_get_orders():
    client.post("/orders", json={
        "customer": "Dana",
        "product": "Phone",
        "quantity": 1
    })

    response = client.get("/orders")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_invalid_order():
    response = client.post("/orders", json={
        "customer": "Ali",
        "product": "Laptop",
        "quantity": -1
    })

    assert response.status_code == 422


def test_order_not_found():
    response = client.get("/orders/999")

    assert response.status_code == 404
