import sqlite3
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    db = Path(tmp) / "test.db"

    a = sqlite3.connect(db, timeout=0.1)
    b = sqlite3.connect(db, timeout=0.1)

    a.execute("CREATE TABLE counter(value INTEGER)")
    a.execute("INSERT INTO counter VALUES(0)")
    a.commit()

    a.execute("BEGIN IMMEDIATE")
    a.execute("UPDATE counter SET value=value+1")
    print("Writer A holds the transaction.")

    blocked = False

    try:
        b.execute("UPDATE counter SET value=value+1")
    except sqlite3.OperationalError as e:
        print("Writer B:", e)
        blocked = "locked" in str(e).lower()
        b.rollback()

    a.commit()
    assert blocked

    b.execute("UPDATE counter SET value=value+1")
    b.commit()

    value = b.execute("SELECT value FROM counter").fetchone()[0]
    print("Final counter:", value)
    assert value == 2

    print("Concurrency test: PASS")

    a.close()
    b.close()
