import csv
import sqlite3
from pathlib import Path

here = Path(__file__).resolve().parent
con = sqlite3.connect(":memory:")

con.executescript((here / "setup.sql").read_text())

con.execute("""
CREATE UNIQUE INDEX IF NOT EXISTS ux_reading
ON reading(sensor_id, ts)
""")

con.executemany("""
INSERT INTO sensor(sensor_id, machine_id, metric, unit)
VALUES (?, ?, ?, ?)
""", [
    (1, "cnc-01", "temp_c", "C"),
    (2, "cnc-01", "vib_rms", "mm/s")
])

with (here / "readings.csv").open(newline="") as f:
    rows = [
        (int(r["sensor_id"]), r["ts"],
         float(r["value"]), int(r["interval_s"]))
        for r in csv.DictReader(f)
    ]

counts = []

for attempt in range(2):
    con.executemany("""
    INSERT INTO reading(sensor_id, ts, value, interval_s)
    VALUES (?, ?, ?, ?)
    ON CONFLICT(sensor_id, ts) DO UPDATE SET
        value=excluded.value,
        interval_s=excluded.interval_s
    """, rows)

    con.commit()
    count = con.execute("SELECT COUNT(*) FROM reading").fetchone()[0]
    counts.append(count)
    print("Run", attempt + 1, "rows:", count)

assert counts == [3, 3]
print("CSV ingestion: PASS")
con.close()
