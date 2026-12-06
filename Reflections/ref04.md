
## Task 4 - Views and Access Control

### Objective

The objective was to simplify access to sensor
data and protect the database against
unauthorized modifications.

### Implementation

I created a machine_health view that combines
sensor information with readings and calculates
the maximum value and number of readings for
each machine and metric.

I also tested read-only access using file
permissions and SQLite's read-only connection mode.

### Results

- Maximum temperature: 43.0 degrees Celsius.
- Maximum vibration: 2.5 mm/s.
- Temperature readings: 3.
- Vibration readings: 1.
- SELECT operations were successful.
- DELETE operations were rejected.
- All four database records were preserved.
- Write permissions were restored after testing.

### Conclusion

Views simplify data analysis by providing
reusable summaries without duplicating data.

Read-only access helps protect database records
against accidental modifications.

SQLite does not provide native user-based
GRANT and REVOKE permissions. This test used
file permissions and connection-level restrictions.

A view alone does not provide access control.

### Evidence

- `Module04/outputs/task4-access-control.txt`


## Task 4 - Views and Access Control

### Objective

The objective was to simplify access to sensor
data and protect the database against
unauthorized modifications.

### Implementation

I created a machine_health view that combines
sensor information with readings and calculates
the maximum value and number of readings for
each machine and metric.

I also tested read-only access using file
permissions and SQLite's read-only connection mode.

### Results

- Maximum temperature: 43.0 degrees Celsius.
- Maximum vibration: 2.5 mm/s.
- Temperature readings: 3.
- Vibration readings: 1.
- SELECT operations were successful.
- DELETE operations were rejected.
- All four database records were preserved.
- Write permissions were restored after testing.

### Conclusion

Views simplify data analysis by providing
reusable summaries without duplicating data.

Read-only access helps protect database records
against accidental modifications.

SQLite does not provide native user-based
GRANT and REVOKE permissions. This test used
file permissions and connection-level restrictions.

A view alone does not provide access control.

### Evidence

- `Module04/outputs/task4-access-control.txt`


### Comparison with PostgreSQL

PostgreSQL provides role-based access control
through CREATE ROLE, GRANT and REVOKE.

SQLite relies on file permissions and
connection-level access restrictions.

File-based access control is acceptable for
a local edge gateway with trusted processes.

However, a multi-tenant web application requires
more granular permissions and isolation between
different users and tenants.


## Task 5 - BEFORE vs AFTER INSERT Triggers

### Objective

The objective was to compare BEFORE INSERT
and AFTER INSERT triggers and understand
how trigger timing affects data consistency.

### Implementation

I tested both trigger types using a separate
copy of the edge database.

Two vibration readings with the same sensor
ID and timestamp were inserted using values
of 3.5 and 4.5 mm/s.

INSERT OR IGNORE was used to prevent
duplicate readings.

### Results

| Trigger | Readings | Alarms |
|---|---:|---:|
| AFTER INSERT | 1 | 1 |
| BEFORE INSERT | 1 | 2 |

The BEFORE INSERT trigger generated an
additional alarm for the ignored reading.

The AFTER INSERT trigger generated an
alarm only for the successfully inserted
reading.

### Conclusion

AFTER INSERT is more suitable for this
scenario because it prevents alarms from
being generated for ignored readings.

This experiment demonstrated the importance
of trigger timing for database consistency
and reliable industrial monitoring.

The tests were performed on a separate
database copy using transactions and
ROLLBACK to protect the original database.

### Evidence

- `Module04/outputs/task5-trigger-timing.txt`

