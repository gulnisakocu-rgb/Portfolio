# Module 6b — Polyglot Persistence Decision Record

## Workload Decisions

| Workload | Engine | Why | Evidence | Cost accepted | Failure handling |
|---|---|---|---|---|---|
| Month-end report | Parquet + DuckDB | Efficient analytical scans | Module 6a: monthly median 1415.94 ms to 20.29 ms (69.78x); 41.26% compression in the ZSTD comparison | Nightly export | Rebuild analytical copy from SQLite |
| Sensor/job ingest | SQLite | ACID transactions, constraints and UPSERT | Module 4: CSV ingestion returned 3 rows on both runs; constraint testing | Limited network concurrency | Recover from durable SQLite database |
| Vendor metadata | SQLite JSON | Flexible attributes with relational storage | JSON benchmark: indexed SEARCH versus unindexed SCAN | Expression-specific indexes | Validate JSON and maintain indexes |
| Dashboard sessions | SQLite | Transactional key-value lookups and SQL querying | Shelve set/get: 0.891/0.069 s; SQLite: 0.022/0.097 s | More structure than shelve | Recreate expired sessions |
| Concurrent network users | PostgreSQL | Centralized access and concurrency control | Shared server: machine counter observed at 23 | Network dependency and server administration | Restore connectivity and reconnect clients |

## If Kortmann Could Use Only One Engine

I would choose SQLite because it supports reliable operational
transactions, constraints, relational queries, JSON metadata and
key-value access patterns.

The first major limitation would be analytical performance for
large historical reports. Network concurrency would also require
additional architectural decisions.

## Defence Notes

The analytical Parquet copy duplicates operational data.
A scheduled export must refresh it, and failed refreshes must
be detected.

Concurrent writes require transaction control. The shared
PostgreSQL exercise demonstrated successful counter updates,
but the final value alone does not prove that no race occurred.

## Revision After Discussion

Pending peer discussion. Record the challenged decision,
any changed row, and the reason after the defence.


## Measured session-state evidence


| Operation | Shelve | SQLite |
|---|---:|---:|
| Set | 0.891 s | 0.022 s |
| Get | 0.069 s | 0.097 s |

[Original measurements](outputs/kv-results.txt)

SQLite supports transactional updates and SQL queries
across sessions. The write comparison is affected by
different batching mechanisms.

[Local concurrency evidence](outputs/concurrency-results.txt)
