import duckdb
import sqlite3
from pathlib import Path

here = Path(__file__).resolve().parent
csv_path = here / "report_jobpart.csv"
parquet = here / "report_history.parquet"

con = duckdb.connect()

con.execute("""
COPY (
    SELECT
        r.job_id + k * 1000000 AS job_id,
        r.machine_id,
        r.site,
        r.technician,
        r.part_no,
        r.part_price,
        CAST(r.done_on AS DATE) + CAST(k * 91 AS INTEGER) AS done_on
    FROM read_csv_auto(?, header=true, encoding='utf-8') AS r,
         range(0, 10) AS t(k)
) TO ? (FORMAT parquet)
""", [str(csv_path), str(parquet)])

parquet_count, parquet_sum = con.execute(
    "SELECT COUNT(*), ROUND(SUM(part_price), 2) FROM read_parquet(?)",
    [str(parquet)]
).fetchone()

sq = sqlite3.connect(here / "history.db")
sqlite_count, sqlite_sum = sq.execute(
    "SELECT COUNT(*), ROUND(SUM(part_price), 2) FROM report_history"
).fetchone()

print("MODULE 06a — TASK 2")
print("SQLite rows:", sqlite_count)
print("Parquet rows:", parquet_count)
print("SQLite sum:", sqlite_sum)
print("Parquet sum:", parquet_sum)
print("Parquet size (MB):", round(parquet.stat().st_size / 1e6, 2))

if sqlite_count == parquet_count and sqlite_sum == parquet_sum:
    print("DATA CONSISTENCY: PASS")
else:
    print("DATA CONSISTENCY: FAIL")

sq.close()
con.close()
