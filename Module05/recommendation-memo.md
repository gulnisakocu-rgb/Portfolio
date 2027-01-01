# Module 05 — Recommendation Memo

**To:** Yasmin Kaya, Operations Lead
**Subject:** Normalization vs. Denormalization

## Recommendation

I recommend maintaining Third Normal Form (3NF) for transactional data while using a separate denormalized reporting table for dashboard queries.

The repeated indexed benchmark showed 48.407 ms for the normalized query and 42.314 ms for the denormalized query, giving a 1.14x speed improvement.

After removing the reporting index, the normalized query took 49.838 ms, while the denormalized query took 36.612 ms, giving a 1.36x speed improvement.

However, updating one machine location affected only 1 row in the normalized database compared with 4,000 rows in the denormalized table.

Storage measurements showed 3,992 KB for the normalized tables and 10,832 KB for the denormalized table.

To prevent outdated reporting data, I recommend rebuilding the reporting table after each data refresh and validating its results against the normalized tables.

This approach balances data integrity, query performance, and storage costs.

## Benchmark Results

| Metric | Normalized | Denormalized |
|---|---:|---:|
| Repeated indexed latency | 48.407 ms | 42.314 ms |
| Latency after index removal | 49.838 ms | 36.612 ms |
| Rows updated | 1 | 4000 |
| Storage (KB) | 3992 | 10832 |

## Final Decision

Keep the transactional database normalized and use a synchronized denormalized reporting table for dashboard analytics.
