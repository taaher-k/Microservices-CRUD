from fastapi import FastAPI
import sqlite3

app = FastAPI()

def get_db():
    return sqlite3.connect("users.db")

@app.on_event("startup")
def startup():
    db = get_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT
        )
    """)
    db.commit()
    db.close()

@app.post("/users")
def create_user(name: str, email: str):
    db = get_db()
    db.execute("INSERT INTO users (name, email) VALUES (?,?)", (name, email))
    db.commit()
    db.close()
    return {"message": "User created"}

@app.get("/users")
def get_users():
    db = get_db()
    users = db.execute("SELECT * FROM users").fetchall()
    db.close()
    return users
