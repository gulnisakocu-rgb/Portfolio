import sqlite3
import statistics
import time
from pathlib import Path
import duckdb

here = Path(__file__).resolve().parent

sq = sqlite3.connect(here / "history.db")
duck = duckdb.connect()
pq = str(here / "report_history.parquet")

RUNS = 5

DASHBOARD = """
SELECT machine_id, site, technician,
       SUM(part_price) AS cost
FROM {src}
WHERE done_on >= '2026-01-01'
GROUP BY machine_id, site, technician
"""

MONTHLY = """
SELECT strftime(done_on, '%Y-%m') AS month,
       machine_id,
       COUNT(*) AS jobs,
       SUM(part_price) AS cost
FROM {src}
GROUP BY month, machine_id
ORDER BY month, machine_id
"""

def timed_ms(fn):
    start = time.perf_counter()
    fn()
    return (time.perf_counter() - start) * 1000

for name, query in [
    ("Dashboard", DASHBOARD),
    ("Monthly", MONTHLY)
]:
    sqlite_query = query.format(src="report_history").replace("strftime(done_on, '%Y-%m')", "strftime('%Y-%m', done_on)")
    duck_query = query.format(
        src=f"read_parquet('{pq}')"
    )

    def run_sqlite():
        return sq.execute(sqlite_query).fetchall()

    def run_duckdb():
        return duck.execute(duck_query).fetchall()

    assert sorted(run_sqlite()) == sorted(run_duckdb()), "Results differ"
    print("Result equality: PASS")

    sqlite_times = []
    duck_times = []

    for i in range(RUNS):
        sqlite_times.append(timed_ms(run_sqlite))
        duck_times.append(timed_ms(run_duckdb))

    sqlite_median = statistics.median(sqlite_times)
    duck_median = statistics.median(duck_times)

    print("\nMODULE 06a — TASK 3")
    print("Query:", name)
    print("SQLite median:", round(sqlite_median, 2), "ms")
    print("DuckDB median:", round(duck_median, 2), "ms")
    print("Speed ratio:", round(sqlite_median / duck_median, 2), "x")
    print("SQLite range:", round(min(sqlite_times), 2),
          "-", round(max(sqlite_times), 2), "ms")
    print("DuckDB range:", round(min(duck_times), 2),
          "-", round(max(duck_times), 2), "ms")

sq.close()
duck.close()
