"""Task 3 - SQL Injection and Parameter Binding."""

import sqlite3
from pathlib import Path

DB = Path(__file__).with_name("warehouse.db")

if not DB.exists():
    raise SystemExit("Database not found.")

conn = sqlite3.connect(DB)


def vulnerable(name: str):
    sql = f"SELECT customer_id, name FROM customer WHERE name = '{name}'"
    return conn.execute(sql).fetchall()


def safe(name: str):
    sql = "SELECT customer_id, name FROM customer WHERE name = ?"
    return conn.execute(sql, (name,)).fetchall()


if __name__ == "__main__":
    print("TASK 3 - SQL INJECTION DEMO")
    print("Normal input:", vulnerable("Customer 1"))

    try:
        vulnerable("O'Connor")
    except sqlite3.Error as e:
        print("Apostrophe error:", e)

    payload = "' OR '1'='1"

    injected = vulnerable(payload)

    print("Injection payload:", payload)
    print("Vulnerable query rows:", len(injected))
    print("First three rows:", injected[:3])
    print("Safe query result:", safe(payload))
    print("Safe apostrophe input:", safe("O'Connor"))

    conn.close()
