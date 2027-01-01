# Module 6b — Polyglot Persistence

## Learning Goals

- Store and query semi-structured JSON data in SQLite.
- Understand expression indexes and query performance.
- Compare relational and key-value storage.
- Understand ACID, BASE and the CAP theorem.
- Investigate concurrent database access.
- Select appropriate database technologies for different workloads.


## Overview

This module compares storage approaches for operational,
analytical, semi-structured and key-value workloads.

## Task 1 — Local vs Remote

A shared PostgreSQL database was used to explore centralized
access and concurrent updates.

The machine counter reached 23. This confirms that updates
were recorded, but does not independently prove correct
concurrent transaction isolation.

## Task 2 — JSON and Key-Value

### JSON

The JSON experiment is implemented in `json_bench.py`.

The expression index produced:

- Indexed query: SEARCH device USING INDEX ix_device_vendor
- Different expression: SCAN device

The second query could not use the index because its
expression did not match the indexed expression.

### Key-Value

The benchmark is implemented in `kv_compare.py`.

Measured results are saved in `outputs/kv-results.txt`.

SQLite is a practical choice for dashboard sessions when
transaction guarantees and additional SQL queries are useful.

## Task 3 — Decision

See `decision-record.md`.

## Project Preparation

See `project-ticket.md`.

## Reflection

See `../Reflections/ref06b.md`.


## Additional evidence


- [JSON benchmark](json_bench.py)
- [JSON results](outputs/json-results.txt)
- [Concurrency test](concurrency.py)
- [Concurrency results](outputs/concurrency-results.txt)

The local two-writer experiment returned a database lock
and a final counter of 2 after retry.

## Task Pod and Collaboration

Our Task Pod consists of four members:

- [Gülnisa Koçu](https://github.com/gulnisakocu-rgb/Portfolio)
- [Asmin Metin](https://github.com/asminmetin/databases-portfolio)
- [Asım Arman Erdoğan](https://github.com/asimarmanerdogan-crypto/Databases2026)
- [Habiba Aladdin Darwish](https://github.com/Habiba-AladdinDarwish/Darwish_Databases_C2026)

The portfolios document our respective work and learning progress.

## Local and Remote Database Trade-offs

- Centralized access makes sharing a database easier.
- Network connections, credentials and server administration introduce additional complexity.
- Server unavailability can interrupt all connected clients.
- The local SQLite fallback demonstrated a write lock, followed by a successful retry and a final counter of 2.

[Local concurrency evidence](outputs/concurrency-results.txt)

The server failure scenario is a theoretical trade-off, not a separately verified outage experiment.


## Visual Evidence

Visualizations based on documented experimental results.

![SQLite vs. Shelve](pictures/key-value-performance.svg)
