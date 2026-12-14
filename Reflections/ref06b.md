# Reflection 06b — Polyglot Persistence

## What I Learned

In this module, I learned that different database workloads
have different requirements and that selecting a database
engine involves trade-offs.

I worked with JSON data and expression indexes in SQLite.
The query-plan comparison showed that the indexed expression
used SEARCH, while a different JSON expression caused a SCAN.

I also explored the difference between embedded databases
and a shared PostgreSQL server. The shared server made
centralized access possible but introduced network and
availability dependencies.

## Practical Application

I compared key-value access using Python shelve and SQLite.
The benchmark results are saved in Module06b/outputs.

For the Kortmann scenario, I selected SQLite for operational
data and flexible JSON metadata, while using Parquet and
DuckDB for analytical reporting.

## Challenges

The main challenge was understanding why two SQL expressions
that return the same information can produce different
execution plans.

## Reflection

This module helped me understand that database design is
not only about storing information. It is also about
performance, reliability, consistency and maintainability.

I can apply these concepts to my CubeSat health monitoring
project by choosing suitable storage structures for sensor
readings and analytical queries.
