# Module 05 — Normalization vs. Denormalization

## Round 1 — Functional Dependencies

### 1. Functional Dependencies

| Functional Dependency | Classification |
|---|---|
| job_id → machine_id | Domain assumption |
| job_id → technician | Domain assumption |
| machine_id → site | Domain assumption |
| part_no → part_price | Domain assumption |
| machine_id → technician | Observed only |
| site → machine_id | Not supported |

### 2. Candidate Key

The candidate key is (job_id, part_no), assuming
each part appears only once per job.

### 3. ER Diagram — Flat Table

```text
FLAT_JOBPART
-----------------------
job_id
machine_id
site
technician
part_no
part_price
```

### 4. ER Diagram — Normalized Schema

```text
MACHINE
machine_id (PK)
site
    |
    | 1:N
    v
JOB
job_id (PK)
machine_id (FK)
technician
done_on
    |
    | 1:N
    v
JOB_PART
job_id (PK, FK)
part_no (PK, FK)
    |
    | N:1
    v
PART
part_no (PK)
part_price
```

### 5. LLM Comparison

The LLM identified several functional dependencies
from the sample data.

However, machine_id → technician is only observed
in the sample and is not guaranteed by the domain.

A machine can be maintained by different technicians
across different jobs.

Functional dependencies must be based on business
rules rather than observations alone.

### 6. Conclusion

Normalization reduces redundancy by separating
machine, job, and part information.

The normalized schema stores machine locations
and part prices independently from maintenance jobs.

 
## Round 2 — Database Anomalies

- Update anomaly: Changing only one row for cnc-01 created inconsistent site information.
- Insert anomaly: A new part was inserted without an associated job, leaving unrelated fields NULL.
- Delete anomaly: Deleting the only P-0002 record removed its price information.

## Round 7 — Harvest and Curiosities

1. CROSS JOIN generated 200,000 rows from 20,000 jobs and 10 parts.
2. SELECT DISTINCT produced only 10 unique parts because the generated data used the same 10 part numbers.
3. SQLite can store numeric prices as TEXT, but REAL is more appropriate for this exercise.
4. The dbstat table showed that denormalization increased storage requirements.
5. Removing the reporting index improved measured query performance.
6. Foreign keys must be enabled explicitly in SQLite connections.

### Sources
- Module 05 course instructions, Rounds 1–7.
- Module05/outputs/round3-results.txt
- Module05/outputs/round4-plans.txt
- Module05/outputs/round5-results.txt
- Module05/outputs/round5-no-index-timings.txt

### Peer Exchange
Pending discussion with another pod.
