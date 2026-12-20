# Module 06a — DuckDB

## Learning Goals

- Understand column-oriented analytical databases.
- Convert SQLite data into Parquet files.
- Compare SQLite and DuckDB using reproducible benchmarks.
- Analyze execution plans with EXPLAIN ANALYZE.
- Understand the differences between OLTP and OLAP.
- Evaluate data consistency and refresh strategies.


## Coursework
- [Data preparation](prepare.py)
- [Parquet conversion](to_parquet.py)
- [Benchmark](race.py)
- [Query plan](plan.py)
- [Boundary test](boundary.py)
- [Decision memo](decision-memo.md)
- [Notes](duckdb-notes.md)
- [Reflection](../Reflections/ref06a.md)

The monthly benchmark requires a corrected SQL dialect comparison.


## Verified results


- [Benchmark](outputs/race-verified.txt)
- [Execution plans](outputs/plan-results.txt)
- [Boundary test](outputs/boundary-results.txt)

Dashboard speed ratio: 172.66x.
Monthly report speed ratio: 69.78x.
