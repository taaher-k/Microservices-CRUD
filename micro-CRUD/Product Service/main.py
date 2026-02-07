from fastapi import FastAPI
import sqlite3

app = FastAPI()

def get_db():
    return sqlite3.connect("products.db")

@app.on_event("startup")
def startup():
    db = get_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            price INTEGER
        )
    """)
    db.commit()
    db.close()

@app.post("/products")
def create_product(name: str, price: int):
    db = get_db()
    db.execute("INSERT INTO products (name, price) VALUES (?,?)", (name, price))
    db.commit()
    db.close()
    return {"message": "Product created"}

@app.get("/products")
def get_products():
    db = get_db()
    products = db.execute("SELECT * FROM products").fetchall()
    db.close()
    return products
