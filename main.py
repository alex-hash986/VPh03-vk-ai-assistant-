from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()

# Простая база данных
conn = sqlite3.connect('crm.db', check_same_thread=False)
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS clients (id INTEGER PRIMARY KEY, name TEXT, status TEXT)''')
conn.commit()

class Client(BaseModel):
    name: str
    status: str

@app.post("/clients/")
def add_client(client: Client):
    cursor.execute("INSERT INTO clients (name, status) VALUES (?, ?)", (client.name, client.status))
    conn.commit()
    return {"message": "Client added"}

@app.get("/clients/")
def get_clients():
    cursor.execute("SELECT * FROM clients")
    return cursor.fetchall()