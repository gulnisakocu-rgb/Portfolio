import sqlite3
from pathlib import Path
from statistics import median
from time import perf_counter
DB = Path(__file__).with_name('warehouse.db')
DASHBOARD = '''SELECT c.city, COUNT(DISTINCT c.customer_id) AS customers,
SUM(ol.qty * p.price) AS revenue
FROM customer c JOIN orders o ON o.customer_id = c.customer_id
JOIN order_line ol ON ol.order_id = o.order_id
JOIN product p ON p.product_id = ol.product_id
WHERE o.ordered_on >= '2025-01-01' AND o.ordered_on < '2026-01-01'
GROUP BY c.city ORDER BY revenue DESC'''
DAY = '''SELECT o.order_id, o.ordered_on, c.name FROM orders o
JOIN customer c ON c.customer_id = o.customer_id
WHERE o.ordered_on = '2026-02-14' '''
INDEXES = [('ix_orders_ordered_on','orders(ordered_on)'), ('ix_orderline_order','order_line(order_id)'), ('ix_orderline_product','order_line(product_id)')]
def measure(conn, label, query, batch=1):
    print('\n' + label)
    plan = [r[3] for r in conn.execute('EXPLAIN QUERY PLAN ' + query)]
    for line in plan:
        print(line)
    result = conn.execute(query).fetchall()  # warm-up
    times = []
    for _ in range(3):
        start = perf_counter()
        for _ in range(batch):
            conn.execute(query).fetchall()
        times.append((perf_counter()-start)*1000/batch)
    print('Runs (ms/query):', ', '.join(f'{t:.4f}' for t in times))
    print(f'Median: {median(times):.4f} ms/query; rows: {len(result)}')
    return plan, median(times), sorted(result)

def main():
    if not DB.is_file():
        raise SystemExit('warehouse.db not found')
    with sqlite3.connect(DB) as conn:
        print('SQLite version:', sqlite3.sqlite_version)
        for name, _ in INDEXES:
            conn.execute(f'DROP INDEX IF EXISTS {name}')
        baseline = measure(conn, 'Dashboard: baseline', DASHBOARD)
        day_before = measure(conn, 'Single day: baseline', DAY, 100)
        summary = [('Baseline', baseline[1], '—')]
        previous = baseline
        for name, target in INDEXES:
            conn.execute(f'CREATE INDEX {name} ON {target}')
            current = measure(conn, 'Dashboard: added ' + name, DASHBOARD)
            assert current[2] == baseline[2], 'Dashboard result changed'
            changed = 'yes' if current[0] != previous[0] else 'no'
            print('Plan changed:', changed)
            print(f'Time change vs previous: {(current[1]/previous[1]-1)*100:+.2f}%')
            summary.append((name, current[1], changed))
            previous = current
            if name == INDEXES[0][0]:
                day_after = measure(conn, 'Single day: indexed', DAY, 100)
                assert day_after[2] == day_before[2]
                print(f'Single-day speedup: {day_before[1]/day_after[1]:.2f}x')
        measure(conn, 'Product filter', 'SELECT * FROM order_line WHERE product_id = 42')
        measure(conn, 'Function-wrapped date', "SELECT * FROM orders WHERE date(ordered_on) = '2026-02-14'")
        print('\nDashboard summary (cumulative indexes)')
        for label, ms, changed in summary:
            print(f'{label}: {ms:.4f} ms; plan changed: {changed}')
        conn.commit()


if __name__ == "__main__":
    main()
