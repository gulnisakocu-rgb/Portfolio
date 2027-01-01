# Module 03 – LLM-Assisted SQL & Query Profiling

## Learning Goals

- Write complex SQL queries using joins and aggregation.
- Analyze query execution with EXPLAIN QUERY PLAN.
- Measure the performance impact of indexes.
- Verify AI-generated SQL for correctness.
- Prevent SQL injection using parameterized queries.
- Express SQL queries using relational algebra.


## Overview

This module focuses on SQL query generation,
verification, optimization and security using
SQLite and AI-assisted development.

## Tasks

- [x] Task 1 – SQL Queries
- [x] Task 2 – Index Benchmark
- [x] Task 3 – SQL Injection
- [x] Task 4 – Relational Algebra
- [x] Task 5 – Window Functions and Subqueries
- [x] Pod Study – Task A: Plan Safari
- [x] Pod Study – Task B: Algebra Check
- [ ] Pod Study – Task C: Pending

## Project Files

- [Database Setup](setup.sql)
- [Task 1 SQL](task1.sql)
- [Benchmark Script](bench.py)
- [SQL Injection Demo](injection_demo.py)
- [Task 5 SQL](task5.sql)
- [Plan Safari](plan-safari.sql)
- [SQL Notes](sql-notes.md)
- [Execution Results](outputs/)
- [Reflection](../Reflections/ref03.md)

## Key Findings

- Database contains 60,000 orders.
- Single-day query achieved a 15.02x speedup.
- Indexes do not always improve performance.
- Parameterized queries prevented the tested
  SQL injection.
- Three alternative queries returned identical
  results for 400 customers and 12,000 late orders.

## Tools

- SQLite
- Python
- Zed
- Git and GitHub
- ChatGPT

## Status

Individual tasks and Pod Study Tasks A and B
are completed. Task C remains pending until
another pod's results are available.

## Task Pod and Collaboration

Our Task Pod consists of four members:

- [Gülnisa Koçu](https://github.com/gulnisakocu-rgb/Portfolio)
- [Asmin Metin](https://github.com/asminmetin/databases-portfolio)
- [Asım Arman Erdoğan](https://github.com/asimarmanerdogan-crypto/Databases2026)
- [Habiba Aladdin Darwish](https://github.com/Habiba-AladdinDarwish/Darwish_Databases_C2026)

The portfolios document our respective work and learning progress.


## Visual Evidence

Visualizations based on documented experimental results.

![Index Performance Comparison](pictures/index-performance.svg)
