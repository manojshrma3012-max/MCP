import os
from envs.myenv.Lib import json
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

init_db()    


@mcp.tool
def add_expense(date: str, amount: float, category: str, subcategory: str = ' ', note: str = ' ') -> dict:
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

@mcp.tool
def get_expenses() -> list[dict]:
    """Retrieves all expenses from the database."""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM expenses')
    rows = cursor.fetchall()
    conn.close()
    return [
        {
            "id": row[0],
            "date": row[1],
            "amount": row[2],
            "category": row[3],
            "subcategory": row[4],
            "note": row[5]
        }
        for row in rows
    ]


def get_expanses_by_date_range(start_date: str, end_date: str) -> list[dict]:
    """Retrieves expenses within a specified date range."""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM expenses
        WHERE date BETWEEN ? AND ?
    ''', (start_date, end_date))
    rows = cursor.fetchall()
    conn.close()
    return [
        {
            "id": row[0],
            "date": row[1],
            "amount": row[2],
            "category": row[3],
            "subcategory": row[4],
            "note": row[5]
        }
        for row in rows
    ]
def summarize_expenses_by_date_range(start_date: str, end_date: str) -> dict:
    """Summarizes expenses within a specified date range."""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT category, SUM(amount) FROM expenses
        WHERE date BETWEEN ? AND ?
        GROUP BY category
    ''', (start_date, end_date))
    total_amount = cursor.fetchone()[0] or 0.0
    conn.close()
    return {
        "start_date": start_date,
        "end_date": end_date,
        "total_amount": total_amount
    }

@mcp.prompt
def categories():
    """Read fresh each time so you can add new categories without restarting the server."""
    with open("categories.json", "r") as f:
        return json.load(f)

if __name__ == "__main__":
    mcp.run()