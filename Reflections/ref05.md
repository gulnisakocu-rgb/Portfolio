# Reflection 05 — Normalization vs. Denormalization

## What I Learned

In this module, I explored functional dependencies, candidate keys, and database normalization from 1NF to 3NF.

I created a dataset containing 200,000 job-part records and decomposed it into four normalized tables: machine, part, job, and job_part.

I also created a denormalized reporting table and compared query execution times, update costs, and storage requirements.

## Practical Work

I demonstrated update, insert, and delete anomalies using SQL.

The normalized database required updating only one row when changing a machine location, while the denormalized reporting table required updating 4,000 rows.

The normalized tables occupied 3,992 KB, compared with 10,832 KB for the denormalized reporting table.

The repeated indexed benchmark measured 48.407 ms for the normalized query and 42.314 ms for the denormalized query.

After removing the reporting index, the measured times were 49.838 ms and 36.612 ms respectively.

## Challenges and Problem Solving

One challenge was understanding why an index does not always improve query performance.

I investigated this by comparing SQLite query plans and measuring execution times before and after removing the reporting index.

I also learned that query performance should be evaluated using repeated measurements rather than a single execution.

## Reflection

This module helped me understand that database design involves trade-offs between data integrity, storage efficiency, and read performance.

I would keep transactional data normalized while using a synchronized reporting table when dashboard performance justifies the additional maintenance cost.

## Support and Feedback

Peer feedback is still pending.

## Evidence

- Module05/normalization-notes.md
- Module05/round2-anomalies.sql
- Module05/round3-build.sql
- Module05/round4-benchmark.sql
- Module05/round4-timings.py
- Module05/round5-cost.sql
- Module05/recommendation-memo.md
- Module05/outputs/
