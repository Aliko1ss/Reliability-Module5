
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import datetime, timezone
from pathlib import Path
import json

app = FastAPI(
    title="Order Management System",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "orders.json"


class OrderCreate(BaseModel):
    customer: str = Field(min_length=2, max_length=100)
    product: str = Field(min_length=2, max_length=100)
    quantity: int = Field(gt=0, le=10000)


def load_orders():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_orders(orders):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(orders, file, ensure_ascii=False, indent=4)


@app.get("/")
def home():
    return {"service": "Order Management System", "status": "running"}


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "OMS",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.post("/orders", status_code=201)
def create_order(order: OrderCreate):
    orders = load_orders()

    new_order = {
        "id": len(orders) + 1,
        "customer": order.customer,
        "product": order.product,
        "quantity": order.quantity,
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    orders.append(new_order)
    save_orders(orders)

    return new_order


@app.get("/orders")
def get_orders():
    return load_orders()


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    orders = load_orders()

    for order in orders:
        if order["id"] == order_id:
            return order

    raise HTTPException(status_code=404, detail="Order not found")
