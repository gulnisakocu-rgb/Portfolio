# Module 4 - Integrity Constraints and Triggers

## Pod Study - Task A: Acceptance Test

### Objective

Investigate how SQLite integrity constraints
prevent invalid data from entering a database.

### Results

The unconstrained table was designed to accept
invalid temperatures, incorrect data types and
unsupported metric names.

The constrained table used STRICT mode,
PRIMARY KEY, NOT NULL and CHECK constraints.

The invalid metric and duplicate primary key
were rejected.

Valid readings of 41.5 and 45.0 were accepted.

NULL was accepted because the value column
did not have a NOT NULL constraint.

### Limitations

A CHECK constraint does not automatically
reject NULL values.

A plausible measurement can still be incorrect
in the real world, even if it satisfies all
database constraints.

The selected numerical range is illustrative
and does not represent metric-specific limits.

### Conclusion

Database constraints improve data integrity,
but they cannot guarantee that every accepted
measurement is factually correct.

### Evidence

- Module04/acceptance-test.sql
- Module04/outputs/acceptance-test.txt

## Task 1 - Prove the Constraints Work

### Results

- Valid sensor readings were accepted.
- CHECK rejected the out-of-range value of 9000.
- STRICT typing rejected text in a REAL column.
- FOREIGN KEY rejected an unknown sensor ID.
- UNIQUE rejected a duplicate machine and metric combination.
- The generated column calculated 41.5 automatically.

### Conclusion

All six tests produced the expected results.
Database constraints prevent invalid data from
being stored. However, valid data types and
ranges do not guarantee factual accuracy.

The numerical limits are illustrative.
The generated energy calculation is only
physically meaningful for appropriate input units.

### Evidence

- `Module04/setup.sql`
- `Module04/task1.sql`
- `Module04/outputs/task1-constraints.txt`


## Task 2 - Idempotent Edge Ingestion with UPSERT

### SQL Experiment

A unique index was created on sensor_id and ts.

The UPSERT updated the existing reading
from 41.5 to 41.7 without creating a duplicate.

### Python Experiment

Three sensor readings were processed twice.

| Execution | Processed | Total rows |
|-----------|-----------|------------|
| First run | 3 | 4 |
| Second run | 3 | 4 |

### Conclusion

Repeated ingestion did not create duplicate rows.
The unique index and ON CONFLICT clause
allow existing readings to be updated.

Parameterized queries were used to separate
SQL statements from input values.

### Evidence

- `Module04/task2.sql`
- `Module04/ingest.py`
- `Module04/outputs/task2-upsert.txt`
- `Module04/outputs/task2-ingestion.txt`


## Task 3 – Edge Triggers

### Alarm Trigger

A vibration reading of 2.7 mm/s exceeded
the threshold of 2.0 mm/s.

The database automatically created an alarm
for sensor 2.

### Audit Trigger

The reading was updated from 2.7 to 1.4.

The audit trigger automatically recorded
the old value, new value and timestamp.

### Conclusion

Triggers allow the database to automatically
respond to events and track changes without
requiring external application logic.

### Evidence

- `Module04/task3.sql`
- `Module04/outputs/task3-triggers.txt`


### Trigger Performance Benchmark

Number of inserted readings: 10000

- Without triggers: 10.539 ms
- With triggers: 26.418 ms
- Overhead: 150.68%

Each test was repeated five times.
The median execution time was used.

Triggers increased the insertion time because
the database performed additional operations
to generate alarms.

The benchmark used an in-memory database copy
and measured insert performance, not update
or disk-write performance.

### Benchmark Evidence

- `Module04/trigger-benchmark.py`
- `Module04/outputs/task3-benchmark.txt`


### Trigger Performance Benchmark

Number of inserted readings: 10000

- Without triggers: 10.539 ms
- With triggers: 26.418 ms
- Overhead: 150.68%

Each test was repeated five times.
The median execution time was used.

Triggers increased the insertion time because
the database performed additional operations
to generate alarms.

The benchmark used an in-memory database copy
and measured insert performance, not update
or disk-write performance.

### Benchmark Evidence

- `Module04/trigger-benchmark.py`
- `Module04/outputs/task3-benchmark.txt`

