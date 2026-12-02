# Module 3 — SQL Notes

## Task 1 — LLM-generated SQL and verification

### Exact LLM prompt
> SQLite schema: `customer(customer_id, name, city)`, `product(product_id, sku, price)`, `orders(order_id, customer_id, ordered_on, status)`, `order_line(order_id, product_id, qty)`. Write a query that returns, for each city, the number of distinct customers and the total revenue (sum of `qty*price`) of orders placed in 2025, ordered by revenue descending.

### Generated SQL
See `task1.sql`. The SQL uses joins between all four tables, `COUNT(DISTINCT c.customer_id)`, `SUM(ol.qty * p.price)`, and a half-open date range for 2025.

### Predicted query plan (before execution)
- `SCAN order_line`: no index on `order_line.order_id` or other join columns.
- `SEARCH orders USING INTEGER PRIMARY KEY`: each line points to an order.
- `SEARCH customer USING INTEGER PRIMARY KEY`: order points to a customer.
- `SEARCH product USING INTEGER PRIMARY KEY`: each line points to a product.
- Temporary B-trees likely for `GROUP BY`, `COUNT(DISTINCT)`, and `ORDER BY`.

### Actual query plan — SQLite 3.46.1, no added indexes
```text
(10, 0, 0, 'SCAN ol')
(12, 0, 0, 'SEARCH o USING INTEGER PRIMARY KEY (rowid=?)')
(19, 0, 0, 'SEARCH c USING INTEGER PRIMARY KEY (rowid=?)')
(22, 0, 0, 'SEARCH p USING INTEGER PRIMARY KEY (rowid=?)')
(25, 0, 0, 'USE TEMP B-TREE FOR GROUP BY')
(74, 0, 0, 'USE TEMP B-TREE FOR count(DISTINCT)')
(77, 0, 0, 'USE TEMP B-TREE FOR ORDER BY')
```

### Actual results
| City | Distinct customers with 2025 orders | Revenue |
|---|---:|---:|
| Bielefeld | 500 | 11242176.0 |
| Gütersloh | 500 | 8422344.0 |
| Münster | 500 | 5493504.0 |
| Paderborn | 500 | 2815656.0 |

### Verification and correctness
- Row counts verified: 2,000 customers, 500 products, 60,000 orders, 240,000 order lines.
- `COUNT(DISTINCT ...)` prevents counting the same customer multiple times when the customer has multiple orders or order lines.
- The date range `>= '2025-01-01' AND < '2026-01-01'` correctly includes all dates in 2025.
- The query counts customers **who ordered in 2025**, not all registered customers in each city. Customers without 2025 orders are excluded by the inner joins.
- All order statuses are included because the prompt did not restrict them to `shipped` or `paid`. Revenue here is *gross line value*, not necessarily recognized revenue.
- Query ran successfully and returned four city rows sorted by descending revenue.

### Surprises / questions
- The engine starts with a full scan of `order_line` even though the date filter belongs to `orders`.
- Temporary B-trees are needed for grouping, distinct counts, and ordering.
- Question: Would an index on `orders(ordered_on)` help this aggregate-heavy dashboard, or would SQLite still scan order lines?

### Environment
Generated and executed locally using Python's `sqlite3` module, SQLite 3.46.1. Plans can vary by SQLite version and statistics.
## Task 2 — Index Benchmark

### LLM Prompt

"Optimize the warehouse dashboard query for SQLite. Suggest suitable indexes and explain their expected impact on query execution."

### AI-Suggested Indexes

- `ix_orders_ordered_on` on `orders(ordered_on)`
- `ix_orderline_order` on `order_line(order_id)`
- `ix_orderline_product` on `order_line(product_id)`

### Experimental Method

The benchmark was executed locally using Python and SQLite 3.49.1. Each dashboard query was measured three times, and the median execution time was recorded. Indexes were added cumulatively, one at a time. EXPLAIN QUERY PLAN was used before measuring performance.

### Dashboard Benchmark Results

| Configuration | Median (ms) | Plan changed |
|---|---:|---|
| Baseline | 77.0416 | — |
| Added date index | 74.3895 | No |
| Added order line index | 253.0903 | Yes |
| Added product index | 346.0710 | No |

### Analysis

The date index alone did not change the dashboard query plan. The small improvement of 3.44% may be explained by measurement variability.

After adding the order line index, SQLite changed from scanning the order_line table to an index-driven join. However, execution time increased by 240.22% compared with the previous configuration.

Adding the product index did not change the dashboard query plan. The measured execution time increased, but this cannot be directly attributed to the unused index.

### Single-Day Lookup

| Configuration | Median (ms) | Query plan |
|---|---:|---|
| Without index | 1.6560 | SCAN o |
| With index | 0.1103 | SEARCH o USING INDEX ix_orders_ordered_on |

The indexed query was 15.02 times faster. Both configurations returned 111 rows, confirming that the row count remained unchanged.

### Negative Results

The product index was not used by the dashboard query because the product table was accessed through its primary key. However, filtering order_line directly by product_id used ix_orderline_product and returned 480 rows.

Applying the date() function to ordered_on resulted in SCAN orders despite the existing date index. The median execution time was 4.3553 ms.

### AI Verification and Reflection

The experiment demonstrated that AI-generated optimization suggestions must be verified rather than accepted automatically. An index can change the execution plan without improving performance. Selectivity, aggregation and table lookups influence whether an index is beneficial.

The most surprising result was that the index-driven dashboard query was slower than the original full scan, while the selective single-day lookup benefited significantly from indexing.

### Evidence

- `bench.py`
- `outputs/task2-benchmark.txt`
- Actual EXPLAIN QUERY PLAN outputs
- Three execution-time measurements per configuration
## Task 3 — SQL Injection and Parameter Binding

### Objective

The objective of this experiment was to demonstrate the security risks of SQL string concatenation and verify that parameterized queries prevent SQL injection.

### Experimental Results

| Test | Observed result |
|---|---|
| Normal customer input | Returned Customer 1 |
| Apostrophe input (O'Connor) | SQL syntax error |
| Injection against vulnerable query | Returned all 2,000 customers |
| Injection against parameterized query | Returned an empty list |
| Apostrophe input against parameterized query | Returned an empty list without errors |

### Injection Payload

`' OR '1'='1`

The vulnerable query interpreted the user input as part of the SQL statement. As a result, the condition became true for every customer and returned all 2,000 records.

The parameterized query treated the same input as a literal value rather than executable SQL.

### Why Manual Escaping Is Not a Reliable Solution

Manually escaping or filtering apostrophes is unreliable because SQL injection is not limited to quotation marks. Different SQL contexts, data types, encodings and database-specific syntax can introduce additional vulnerabilities.

Bound parameters separate SQL instructions from user-supplied values. The database driver is responsible for binding these values correctly, reducing the risk of SQL injection and syntax errors.

SQL identifiers, such as table and column names, cannot normally be bound as values and must be handled through strict allowlists.

### Conclusion

The experiment demonstrated that a query can be functional but insecure. Parameter binding prevented the tested SQL injection and handled legitimate apostrophes without causing syntax errors.

### Evidence

- `Module03/injection_demo.py`
- `Module03/outputs/task3-injection.txt`
- Local execution results confirming the difference between vulnerable and parameterized queries.
## Task 4 — Relational Algebra

### Objective

The objective is to represent the SQL dashboard query from Task 1 using extended relational algebra and verify that both representations have the same meaning.

### Relation Aliases

- C = customer
- O = orders
- L = order_line
- P = product

### Step 1 — Join

J = C ⋈(C.customer_id = O.customer_id) O ⋈(O.order_id = L.order_id) L ⋈(L.product_id = P.product_id) P

The four relations are combined using their corresponding identifiers.

### Step 2 — Selection (σ)

F = σ(ordered_on ≥ '2025-01-01' AND ordered_on < '2026-01-01')(J)

Only orders placed in 2025 are selected.

### Step 3 — Grouping and Aggregation (γ)

G = γ(city; COUNT_DISTINCT(C.customer_id) → customers, SUM(L.qty × P.price) → revenue)(F)

The records are grouped by city. Distinct customers are counted, and total revenue is calculated.

### Step 4 — Projection (π)

R = π(city, customers, revenue)(G)

Only the required output attributes are retained.

### Step 5 — Sorting (τ)

Result = τ(revenue DESC)(R)

The final results are sorted by revenue in descending order.

### Verification

The relational algebra expression corresponds to the SQL query from Task 1. The join conditions, date filter, distinct customer count, revenue calculation and sorting have the same logical meaning.

Extended relational algebra is required because aggregation, distinct counting and sorting are not part of classical relational algebra. SQL duplicate-preserving semantics must be retained before aggregation.

### Query Plan Evidence

The actual SQLite execution plan from Task 1 showed:

- SCAN ol
- SEARCH o USING INTEGER PRIMARY KEY
- SEARCH c USING INTEGER PRIMARY KEY
- SEARCH p USING INTEGER PRIMARY KEY
- USE TEMP B-TREE FOR GROUP BY
- USE TEMP B-TREE FOR count(DISTINCT)
- USE TEMP B-TREE FOR ORDER BY

Relational algebra describes the logical meaning of the query, whereas EXPLAIN QUERY PLAN describes its physical execution strategy.

### Conclusion

Representing SQL in relational algebra helps verify AI-generated queries independently of their execution strategy. A query that executes successfully is not necessarily logically correct.

### Evidence

- `Module03/task1.sql`
- `Module03/outputs/task1-results.txt`
- Relational algebra representation above.
## Task 5 — Window Functions and Subqueries

### Objective

The objective was to rewrite the original GROUP BY
query using a correlated subquery and a window
function, and to compare their execution plans,
readability and correctness.

### Query Plan Comparison

| Method | Execution strategy | Observation |
|---|---|---|
| GROUP BY | SCAN, primary key SEARCH, temporary B-trees | Simple and readable |
| Correlated subquery | Repeated table scans | Potentially expensive |
| Window function | Co-routines and temporary B-trees | Flexible but more complex |

### AI-Assisted SQL Generation

The original report uses GROUP BY. The LLM was
asked to generate two alternative implementations:
a correlated subquery and a window function.

The correlated subquery uses EXISTS to exclude
customers without late orders.

The window function uses COUNT(*) OVER
(PARTITION BY customer_id) and DISTINCT to
return one row per customer.

### Correctness Verification

All three queries were executed locally and their
complete sorted results were compared using Python.

Actual verification results:

- GROUP BY rows: 400
- Correlated subquery rows: 400
- Window function rows: 400
- GROUP BY == Correlated: True
- GROUP BY == Window: True
- Total late orders: 12000

All three implementations returned identical
results for the generated dataset.

### Observations

The GROUP BY query is the most readable solution
for this particular reporting requirement.

The correlated subquery performs repeated scans
of the orders table, which may negatively affect
performance.

The window function requires additional processing
and temporary B-trees for DISTINCT and ORDER BY.

Execution times were not measured in this task,
so performance conclusions are based on the
observed query plans rather than timing results.

### Conclusion

Different SQL implementations can produce identical
results while using different execution strategies.

AI-generated SQL should be verified through actual
execution, result comparison and query plan analysis
rather than accepted solely because it runs.

### Evidence

- `Module03/task5.sql`
- `Module03/outputs/task5-results.txt`
- `Module03/outputs/task5-verification.txt`
## Pod Study — Task A: Plan Safari

### Environment

- SQLite CLI version: 3.43.2
- Python SQLite version: 3.49.1
- Database: Module03/legacy-safari.db

A copy of the Module02 legacy database was used
to preserve the original database.

### Predictions and Actual Results

| Query | Prediction | Before index | After index |
|---|---|---|---|
| Technician equality | SCAN | SCAN | SEARCH |
| Machine name equality | SCAN | SCAN | SCAN |
| Leading-wildcard LIKE | SCAN | SCAN | SCAN |

All three initial predictions matched the actual
execution plans.

### Index Creation

CREATE INDEX ix_job_tech ON maint_job(technician);

After creating the index, the technician equality
query changed from a full table scan to:

SEARCH maint_job USING INDEX ix_job_tech (technician=?)

The machine query remained unchanged because the
new index belongs to a different table.

The LIKE query remained a full table scan because
the leading wildcard prevents an efficient B-tree
prefix search.

### Negative Result

The following condition was tested:

WHERE LOWER(technician) = 'beier';

Actual query plan:

SCAN maint_job

Wrapping the indexed column in a function prevented
SQLite from using the ordinary technician index
for an efficient search.

### SQLite Version Observation

The SQLite CLI uses version 3.43.2, whereas the
Python benchmark uses version 3.49.1.

Different SQLite versions may produce different
execution plans. Therefore, the software version
should be documented when comparing experiments.

### Conclusion

Creating an index does not guarantee that SQLite
will use it. Index effectiveness depends on the
query conditions and the available indexes.

EXPLAIN QUERY PLAN provides direct evidence of
the selected execution strategy.

### Evidence

- `Module03/plan-safari.sql`
- `Module03/outputs/plan-safari.txt`
## Pod Study — Task B: Algebra Check

### Selected SQL Query

SELECT * FROM maint_job
WHERE technician = 'Beier';

### LLM-Generated Relational Algebra

σ_(technician = 'Beier')(maint_job)

### Explanation

The selection operator (σ) filters the rows
of the maint_job relation and returns only
the maintenance jobs assigned to Beier.

A projection operator (π) is not required
because SELECT * returns all attributes.

A join operator (⋈) is not required because
the query accesses only one table.

### Verification

The relational algebra expression matches
the logical meaning of the SQL query.

The execution plan changed from SCAN to SEARCH
after creating the technician index, but the
logical meaning of the query remained unchanged.

### Conclusion

Relational algebra describes what a query does,
whereas the execution plan describes how SQLite
executes it.

### Evidence

- `Module03/plan-safari.sql`
- `Module03/outputs/plan-safari.txt`
### Personal Understanding

The query returns only maintenance jobs assigned
to the technician Beier, not all maintenance jobs.

The WHERE clause represents the selection
operation (σ) in relational algebra.

Adding an index changes how SQLite retrieves
the records, but does not change the logical
meaning of the query.
## Pod Study – Task C

Pending: Results from another pod are not yet
available for comparison.
