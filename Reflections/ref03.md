# Reflection 03 – LLM-Assisted SQL & Query Profiling

## What I learned

In this module, I learned how to generate,
verify, optimize and secure SQL queries using
SQLite and AI assistance.

I worked with a database containing 60,000
orders and used EXPLAIN QUERY PLAN to understand
how SQLite executes different queries.

## Most surprising finding

Before this module, I expected indexes to
always improve query performance.

However, the benchmark showed that the original
dashboard query took 77.0416 ms, while the
configuration with all three indexes took
346.0710 ms.

In contrast, the single-day query improved
from 1.6560 ms to 0.1103 ms, resulting in
a 15.02x speedup.

This demonstrated that index effectiveness
depends on the query and its selectivity.

## SQL Security

The SQL injection experiment demonstrated
that an insecure query could return all
2,000 customer records.

Using parameterized queries prevented the
tested injection and handled apostrophes
without syntax errors.

## Relational Algebra

I learned to distinguish between the logical
meaning of a query and its physical execution.

Relational algebra describes what a query
does, while the execution plan explains
how SQLite executes it.

## Query Verification

I compared GROUP BY, correlated subqueries
and window functions.

All three approaches returned identical
results: 400 customers and 12,000 late orders.

This demonstrated the importance of verifying
query results rather than simply checking
whether a query executes successfully.

## Use of AI

I used ChatGPT to assist with SQL generation,
Python scripts, debugging and documentation.

The generated solutions were tested locally
using SQLite, actual execution plans and
benchmark measurements.

## Conclusion

The main lesson from this module is that
AI-generated SQL should not be trusted blindly.

Correctness, performance and security must
be verified independently through practical
experiments and measurable evidence.

## Remaining Work

Pod Study Task C is pending because results
from another pod are not yet available.
## Challenges and Problem Solving

One difficulty was running the Python benchmark
script correctly. Initially, the script produced
no output. After correcting the indentation of
the main function call, it executed successfully.

Another challenge was understanding why adding
indexes made some queries slower rather than
faster.

## Support and Feedback

I used AI assistance to troubleshoot errors,
interpret execution plans and verify results.

Feedback from another pod is still pending.
