import duckdb
from pathlib import Path

here = Path(__file__).resolve().parent
parquet = here / "report_history.parquet"

con = duckdb.connect()

result = con.execute("""
EXPLAIN ANALYZE
SELECT
    machine_id,
    site,
    technician,
    SUM(part_price) AS cost
FROM read_parquet(?)
GROUP BY machine_id, site, technician
""", [str(parquet)]).fetchall()

print("MODULE 06a — TASK 4")
print("DUCKDB EXPLAIN ANALYZE")
print(result[0][1])

con.close()
