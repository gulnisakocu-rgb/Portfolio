import sqlite3
import time
from statistics import median

source = sqlite3.connect("Module04/edge.db")

def benchmark(with_triggers):
    db = sqlite3.connect(":memory:")
    source.backup(db)
    db.execute("PRAGMA foreign_keys = ON")

    if not with_triggers:
        db.execute("DROP TRIGGER IF EXISTS trg_vib_alarm")
        db.execute("DROP TRIGGER IF EXISTS trg_reading_audit")

    rows = [
        (2, f"benchmark-{i:05d}", 2.7, 1)
        for i in range(10000)
    ]

    start = time.perf_counter()

    db.executemany(
        "INSERT INTO reading(sensor_id, ts, value, interval_s) VALUES (?, ?, ?, ?)",
        rows
    )
    db.commit()

    elapsed = time.perf_counter() - start
    db.close()
    return elapsed

without = median(benchmark(False) for _ in range(5))
with_trigger = median(benchmark(True) for _ in range(5))

print("Records: 10000")
print("Without triggers:", round(without * 1000, 3), "ms")
print("With triggers:", round(with_trigger * 1000, 3), "ms")
print("Overhead:", round((with_trigger / without - 1) * 100, 2), "%")

source.close()
