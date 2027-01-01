# Module 04 - Database Operations and Security

## Learning Goals

- Maintain data integrity using database constraints.
- Implement and test database triggers.
- Apply primary keys, foreign keys and CHECK constraints.
- Implement reproducible and idempotent CSV ingestion.
- Understand transactions and UPSERT operations.


## Overview

This module focuses on reliable database
operations, data integrity, automated monitoring,
access control and trigger performance using SQLite.

## Task 1 - Database Constraints

Implementation and testing of database constraints
to ensure data integrity.

## Task 2 - UPSERT and Data Ingestion

Implementation of UPSERT operations and
parameterized queries using Python and SQLite.

## Task 3 - Triggers and Performance

Implementation of automatic vibration alarms
and audit logging.

A benchmark was performed using 10,000 records.

- Without triggers: 10.539 ms
- With triggers: 26.418 ms
- Overhead: 150.68%

## Task 4 - Access Control

Testing read-only access, file permissions
and database views.

Comparison of SQLite and PostgreSQL
access control mechanisms.

## Task 5 - Trigger Timing

Comparison of BEFORE INSERT and AFTER INSERT
triggers when duplicate readings are ignored.

AFTER INSERT produced one valid alarm,
while BEFORE INSERT produced an additional
alarm for an ignored reading.

## Evidence

Test results and benchmark outputs are
stored in the outputs directory.

## Reflection

[Reflection 04](../Reflections/ref04.md)



## CSV ingestion verification


- [CSV data](readings.csv)
- [Python implementation](ingest_csv.py)
- [Output](outputs/csv-results.txt)

First run: 3 rows.
Second run: 3 rows.
Idempotency verification: PASS.

## Task Pod and Collaboration

Our Task Pod consists of four members:

- [Gülnisa Koçu](https://github.com/gulnisakocu-rgb/Portfolio)
- [Asmin Metin](https://github.com/asminmetin/databases-portfolio)
- [Asım Arman Erdoğan](https://github.com/asimarmanerdogan-crypto/Databases2026)
- [Habiba Aladdin Darwish](https://github.com/Habiba-AladdinDarwish/Darwish_Databases_C2026)

The portfolios document our respective work and learning progress.


## Visual Evidence

Visualizations based on documented experimental results.

![Trigger Performance Comparison](pictures/trigger-performance.svg)
