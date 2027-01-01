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

The monthly SQL dialect comparison was corrected and rerun. See the verified results below.


## Verified results


- [Benchmark](outputs/race-verified.txt)
- [Execution plans](outputs/plan-results.txt)
- [Boundary test](outputs/boundary-results.txt)

Dashboard speed ratio: 172.66x.
Monthly report speed ratio: 69.78x.

## Task Pod and Collaboration

Our Task Pod consists of four members:

- [Gülnisa Koçu](https://github.com/gulnisakocu-rgb/Portfolio)
- [Asmin Metin](https://github.com/asminmetin/databases-portfolio)
- [Asım Arman Erdoğan](https://github.com/asimarmanerdogan-crypto/Databases2026)
- [Habiba Aladdin Darwish](https://github.com/Habiba-AladdinDarwish/Darwish_Databases_C2026)

The portfolios document our respective work and learning progress.

## Detailed Experimental Evidence

| Query | SQLite median | DuckDB median | Speedup |
|---|---:|---:|---:|
| Dashboard | 1282.48 ms | 7.43 ms | 172.66x |
| Monthly | 1415.94 ms | 20.29 ms | 69.78x |

### Query execution plan

The Parquet scan processed 2,000,000 rows. Hash Group By produced 350 rows and had the largest reported operator time: 30 ms.

### Operational workload boundary

| 1,000 operations | SQLite | DuckDB |
|---|---:|---:|
| Inserts | 0.86 ms | 190.21 ms |
| Lookups | 0.98 ms | 112.72 ms |

The insert tests use different transaction behavior and therefore do not establish a fully controlled engine comparison.

[Benchmark evidence](outputs/race-verified.txt) |
[Execution plan](outputs/plan-results.txt) |
[Boundary evidence](outputs/boundary-results.txt)

## Additional Validation Evidence

- [SQLite and Parquet validation](outputs/data-validation.txt)
- [Batch insert benchmark](outputs/executemany-results.txt)


## Visual Evidence

Visualizations based on documented experimental results.

![SQLite vs. DuckDB](pictures/analytical-performance.svg)

![Operational Workload Comparison](pictures/operational-performance.svg)
