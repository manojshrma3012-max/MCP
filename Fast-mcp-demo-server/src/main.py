import os
from fastmcp import FastMCP
import sqlite3
DATABASE_PATH = os.path.join(os.path.dirname(__file__), "data.db")
mcp = FastMCP(name="Expense Tracker")

def init_db():
    """Initializes the SQLite database and creates the necessary tables."""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            subcategory TEXT DEFAULT ' ',
            note TEXT DEFAULT ' '
        )
    ''')
    conn.commit()
    conn.close()


@mcp.tool
def add_expense(date: str, amount: float, category: str, subcategory: str = ' ', note: str = ' ') -> None:
    """Adds a new expense to the database."""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO expenses (date, amount, category, subcategory, note)
        VALUES (?, ?, ?, ?, ?)
    ''', (date, amount, category, subcategory, note))
    conn.commit()
    conn.close()
    return {
        "status": "success",
        "message": "Expense added successfully.",
        "id": cursor.lastrowid
    }    