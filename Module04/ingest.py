import sqlite3
from pathlib import Path

db = Path(__file__).with_name("edge.db")

rows = [
    (1, "2026-03-01 09:00:00", 42.0, 1),
    (1, "2026-03-01 09:01:00", 43.0, 1),
    (2, "2026-03-01 09:00:00", 2.5, 1)
]

with sqlite3.connect(db) as conn:
    conn.execute("PRAGMA foreign_keys = ON")

    conn.executemany("""
        INSERT INTO reading(sensor_id, ts, value, interval_s)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(sensor_id, ts)
        DO UPDATE SET
            value = excluded.value,
            interval_s = excluded.interval_s
    """, rows)

    count = conn.execute(
        "SELECT COUNT(*) FROM reading"
    ).fetchone()[0]

    print("Processed readings:", len(rows))
    print("Total database rows:", count)
