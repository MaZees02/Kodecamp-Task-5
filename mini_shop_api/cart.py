# cart.py
import json
import os
from math import ceil

CART_FILE = "data/cart.json"
PRODUCT_FILE = "data/products.json"

def load_cart():
    if not os.path.exists(CART_FILE):
        return []
    with open(CART_FILE, "r") as f:
        return json.load(f)

def save_cart(cart):
    with open(CART_FILE, "w") as f:
        json.dump(cart, f, indent=4)

def load_products():
    with open(PRODUCT_FILE, "r") as f:
        return json.load(f)

def add_to_cart(product_id: int, qty: int):
    products = load_products()
    cart = load_cart()

    product = next((p for p in products if p["id"] == product_id), None)
    if not product:
        return {"error": "Product not found"}

    existing = next((item for item in cart if item["id"] == product_id), None)

    if existing:
        existing["qty"] += qty
    else:
        cart.append({
            "id": product["id"],
            "name": product["name"],
            "price": product["price"],
            "qty": qty
        })

    save_cart(cart)
    return {"message": "Product added to cart"}

def checkout():
    cart = load_cart()
    total = sum(item["price"] * item["qty"] for item in cart)
    total = ceil(total)  # round up using math module
    return {
        "items": cart,
        "total": total
    }
