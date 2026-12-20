# Decision Memo — SQLite vs. DuckDB

**To:** Lea Winter and Yasmin Kaya

I recommend keeping SQLite as the operational database while moving historical reporting data to Parquet files for analysis with DuckDB.

Our benchmark showed that DuckDB completed the dashboard query in 15.08 ms compared with 2026.65 ms in SQLite, making it approximately 134.38 times faster.

For monthly reporting, DuckDB required 40.61 ms compared with 1786.77 ms in SQLite, achieving a 43.99-fold speed improvement.

The Parquet file contains 2,000,000 records, occupies approximately 2.4 MB, and passed our row-count and total-cost consistency checks.

However, SQLite performed significantly better for individual operations, completing 1,000 inserts in 0.97 ms compared with 213.52 ms in DuckDB.

Therefore, individual inserts, updates, and point lookups should remain in SQLite.

I recommend refreshing the Parquet file automatically every night after the operational shift and validating the row count and total cost against SQLite to detect inconsistencies.

If the analytical copy becomes outdated, management reports may exclude recent maintenance activities and costs, so the system should monitor refresh failures and display the last successful update time.


## Updated benchmark


The previous monthly benchmark contained a SQL dialect error.
The corrected comparison supersedes the earlier monthly results.

Dashboard speed ratio: 172.66x.
Monthly report: SQLite 1415.94 ms, DuckDB 20.29 ms.

[Verified experimental results](outputs/race-verified.txt)
