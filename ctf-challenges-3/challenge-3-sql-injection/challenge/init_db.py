"""
init_db.py
----------
Initialises the SQLite database used by the vulnerable login app.
Run this once before starting app.py.

Usage:
    python3 init_db.py
"""

import os
import sqlite3

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(SCRIPT_DIR, "users.db")

if __name__ == "__main__":
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    # The admin password is long and random - it is NOT meant to be guessed.
    # The vulnerability players need to exploit is SQL injection, not a weak
    # password.
    conn.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        ("admin", "Xk9#mP2$vL8qR@nW"),
    )
    conn.commit()
    conn.close()
    print(f"Database initialised at {DB_PATH}")
