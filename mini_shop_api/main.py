# main.py
from fastapi import FastAPI, HTTPException, Query
import cart
import json

app = FastAPI()

@app.get("/products/")
def get_products():
    try:
        return cart.load_products()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/cart/add")
def add_to_cart(product_id: int = Query(...), qty: int = Query(...)):
    try:
        result = cart.add_to_cart(product_id, qty)
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/cart/checkout")
def checkout_cart():
    try:
        return cart.checkout()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
