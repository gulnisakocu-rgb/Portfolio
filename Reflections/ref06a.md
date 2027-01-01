# Reflection 06a — DuckDB

## Take-away

SQLite is suitable for operational transactions, while DuckDB
is designed for analytical workloads.

## Practical work

I worked with historical data, Parquet compression,
query benchmarks and execution plans.

## Verification

The SQL dialect differences must be checked before
comparing the performance of both database engines.

## Evidence

- [Module 06a](../Module06a/README.md)
- [Decision memo](../Module06a/decision-memo.md)

Personal feedback remains to be confirmed.

## Experimental Observations

The corrected monthly benchmark measured 1415.94 ms in SQLite and 20.29 ms in DuckDB.

The results demonstrate why analytical reporting and transactional workloads should be evaluated separately.

The insert comparison also shows why transaction settings must be considered when interpreting benchmark results.

[Measured results](../Module06a/outputs/race-verified.txt)
