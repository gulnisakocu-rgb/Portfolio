# Module 05 — Recommendation Memo

**To:** Yasmin Kaya, Operations Lead
**Subject:** Normalization vs. Denormalization

## Recommendation

I recommend maintaining Third Normal Form (3NF) for transactional data while using a separate denormalized reporting table for dashboard queries.

The initial benchmark showed 68.572 ms for the normalized query and 60.460 ms for the denormalized query, giving a 1.13x speed improvement.

After removing the reporting index, the normalized query took 63.621 ms, while the denormalized query took 47.297 ms, giving a 1.35x speed improvement.

However, updating one machine location affected only 1 row in the normalized database compared with 4,000 rows in the denormalized table.

Storage measurements showed 3,992 KB for the normalized tables and 10,832 KB for the denormalized table.

To prevent outdated reporting data, I recommend rebuilding the reporting table after each data refresh and validating its results against the normalized tables.

This approach balances data integrity, query performance, and storage costs.

## Benchmark Results

| Metric | Normalized | Denormalized |
|---|---:|---:|
| Initial latency | 68.572 ms | 60.460 ms |
| Latency after index removal | 63.621 ms | 47.297 ms |
| Rows updated | 1 | 4000 |
| Storage (KB) | 3992 | 10832 |

## Final Decision

Keep the transactional database normalized and use a synchronized denormalized reporting table for dashboard analytics.
