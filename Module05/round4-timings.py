import sqlite3
import time
import statistics
from pathlib import Path

DB = Path("Module05/normalize.db")
OUTPUT = Path("Module05/outputs/round4-timings.txt")

normalized_query = """
SELECT m.machine_id, m.site, j.technician,
       SUM(p.part_price) AS cost
FROM job j
JOIN machine m ON m.machine_id = j.machine_id
JOIN job_part jp ON jp.job_id = j.job_id
JOIN part p ON p.part_no = jp.part_no
WHERE j.done_on >= date('2026-03-01')
GROUP BY m.machine_id, j.technician
"""

denormalized_query = """
SELECT machine_id, site, technician,
       SUM(part_price) AS cost
FROM report_jobpart
WHERE done_on >= date('2026-03-01')
GROUP BY machine_id, technician
"""

conn = sqlite3.connect(DB)

def benchmark(query):
    start = time.perf_counter()
    rows = conn.execute(query).fetchall()
    elapsed = (time.perf_counter() - start) * 1000
    return elapsed, rows

# Warm both queries before measuring
benchmark(normalized_query)
benchmark(denormalized_query)

normalized_times = []
denormalized_times = []

for i in range(3):
    if i % 2 == 0:
        a, rows_a = benchmark(normalized_query)
        b, rows_b = benchmark(denormalized_query)
    else:
        b, rows_b = benchmark(denormalized_query)
        a, rows_a = benchmark(normalized_query)

    normalized_times.append(a)
    denormalized_times.append(b)

    print(f"Run {i + 1}: Normalized={a:.3f} ms | Denormalized={b:.3f} ms")

assert sorted(rows_a) == sorted(rows_b), "Query results differ!"

median_a = statistics.median(normalized_times)
median_b = statistics.median(denormalized_times)

result = f"""
MODULE 05 — ROUND 4 BENCHMARK

Normalized median:   {median_a:.3f} ms
Denormalized median: {median_b:.3f} ms

Speed ratio (A/B):   {median_a / median_b:.2f}x

Result rows:         {len(rows_a)}
Data consistency:    PASS
"""

print(result)

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(result, encoding="utf-8")

conn.close()
