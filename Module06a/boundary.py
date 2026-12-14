import sqlite3
import time
import duckdb

N = 1000

def test_sqlite():
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE s(id INTEGER PRIMARY KEY, k TEXT, v REAL)")

    start = time.perf_counter()
    for i in range(N):
        con.execute(
            "INSERT INTO s VALUES (?, ?, ?)",
            (i, f"k{i}", i * 1.5)
        )
    con.commit()
    insert = (time.perf_counter() - start) * 1000

    start = time.perf_counter()
    for i in range(N):
        con.execute(
            "SELECT v FROM s WHERE id = ?", (i,)
        ).fetchone()
    lookup = (time.perf_counter() - start) * 1000

    con.close()
    return insert, lookup

def test_duckdb():
    con = duckdb.connect()
    con.execute("CREATE TABLE s(id INTEGER PRIMARY KEY, k TEXT, v DOUBLE)")

    start = time.perf_counter()
    for i in range(N):
        con.execute(
            "INSERT INTO s VALUES (?, ?, ?)",
            (i, f"k{i}", i * 1.5)
        )
    insert = (time.perf_counter() - start) * 1000

    start = time.perf_counter()
    for i in range(N):
        con.execute(
            "SELECT v FROM s WHERE id = ?", (i,)
        ).fetchone()
    lookup = (time.perf_counter() - start) * 1000

    con.close()
    return insert, lookup

si, sl = test_sqlite()
di, dl = test_duckdb()

print("\nMODULE 06a — TASK 5")
print("Operations:", N)
print("SQLite inserts:", round(si, 2), "ms")
print("DuckDB inserts:", round(di, 2), "ms")
print("SQLite lookups:", round(sl, 2), "ms")
print("DuckDB lookups:", round(dl, 2), "ms")
print("Insert ratio:", round(di / si, 2), "x")
print("Lookup ratio:", round(dl / sl, 2), "x")
