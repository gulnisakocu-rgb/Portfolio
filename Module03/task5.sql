-- Task 5: Window Functions and Subqueries

.print '1. Original GROUP BY Query'

EXPLAIN QUERY PLAN
SELECT c.customer_id, c.name, COUNT(*) AS late_orders
FROM orders o
JOIN customer c ON c.customer_id = o.customer_id
WHERE o.status = 'late'
GROUP BY c.customer_id, c.name
ORDER BY late_orders DESC;

.print '2. Correlated Subquery'

EXPLAIN QUERY PLAN
SELECT c.customer_id, c.name,
    (
        SELECT COUNT(*)
        FROM orders o
        WHERE o.customer_id = c.customer_id
        AND o.status = 'late'
    ) AS late_orders
FROM customer c
WHERE EXISTS (
    SELECT 1
    FROM orders o
    WHERE o.customer_id = c.customer_id
    AND o.status = 'late'
)
ORDER BY late_orders DESC;

.print '3. Window Function'

EXPLAIN QUERY PLAN
SELECT DISTINCT c.customer_id, c.name,
    COUNT(*) OVER (
        PARTITION BY c.customer_id
    ) AS late_orders
FROM orders o
JOIN customer c ON c.customer_id = o.customer_id
WHERE o.status = 'late'
ORDER BY late_orders DESC;

.print '4. Window Function Results (Sample)'

SELECT DISTINCT c.customer_id, c.name,
    COUNT(*) OVER (
        PARTITION BY c.customer_id
    ) AS late_orders
FROM orders o
JOIN customer c ON c.customer_id = o.customer_id
WHERE o.status = 'late'
ORDER BY late_orders DESC
LIMIT 10;
