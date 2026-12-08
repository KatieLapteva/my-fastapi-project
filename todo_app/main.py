
import os
import sqlite3
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI(title="ToDo Service with SQLite")


# ===== Путь к базе данных =====
DATA_DIR = Path(
    os.getenv("DATA_DIR", Path(__file__).parent / "data")
)
DATA_DIR.mkdir(parents=True, exist_ok=True)

DATABASE = DATA_DIR / "todo.db"


# ===== Модель задачи =====
class Item(BaseModel):
    title: str
    description: str = None
    completed: bool = False


# ===== Подключение к SQLite =====
def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# ===== Создаем таблицу, если её нет =====
conn = get_connection()

conn.execute("""
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT 0
)
""")

conn.commit()
conn.close()


# ===== POST /items — создание задачи =====
@app.post("/items")
def create_item(item: Item):
    conn = get_connection()

    cursor = conn.execute(
        """
        INSERT INTO items (title, description, completed)
        VALUES (?, ?, ?)
        """,
        (item.title, item.description, item.completed)
    )

    conn.commit()

    item_id = cursor.lastrowid

    row = conn.execute(
        "SELECT * FROM items WHERE id = ?",
        (item_id,)
    ).fetchone()

    conn.close()

    return dict(row)


# ===== GET /items — получение всех задач =====
@app.get("/items")
def get_items():
    conn = get_connection()

    rows = conn.execute(
        "SELECT * FROM items ORDER BY id"
    ).fetchall()

    conn.close()

    return [dict(row) for row in rows]


# ===== GET /items/{item_id} — получение задачи по ID =====
@app.get("/items/{item_id}")
def get_item(item_id: int):
    conn = get_connection()

    row = conn.execute(
        "SELECT * FROM items WHERE id = ?",
        (item_id,)
    ).fetchone()

    conn.close()

    if row is None:
        raise HTTPException(
            status_code=404,
            detail="Задача не найдена"
        )

    return dict(row)


# ===== PUT /items/{item_id} — обновление задачи =====
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    conn = get_connection()

    cursor = conn.execute(
        """
        UPDATE items
        SET title = ?, description = ?, completed = ?
        WHERE id = ?
        """,
        (item.title, item.description, item.completed, item_id)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(
            status_code=404,
            detail="Задача не найдена"
        )

    row = conn.execute(
        "SELECT * FROM items WHERE id = ?",
        (item_id,)
    ).fetchone()

    conn.close()

    return dict(row)


# ===== DELETE /items/{item_id} — удаление задачи =====
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    conn = get_connection()

    cursor = conn.execute(
        "DELETE FROM items WHERE id = ?",
        (item_id,)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Задача не найдена"
        )

    return {"message": "Задача успешно удалена"}