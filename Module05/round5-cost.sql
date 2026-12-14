-- MODULE 05 — ROUND 5
-- Write Cost and Storage Comparison

PRAGMA foreign_keys = ON;

-- STEP 1: ROW COUNTS BEFORE UPDATE

SELECT 'NORMALIZED BEFORE UPDATE' AS test;

SELECT COUNT(*) AS rows_to_update
FROM machine
WHERE machine_id = 'cnc-02';

SELECT 'DENORMALIZED BEFORE UPDATE' AS test;

SELECT COUNT(*) AS rows_to_update
FROM report_jobpart
WHERE machine_id = 'cnc-02';

-- STEP 2: UPDATE NORMALIZED TABLE

UPDATE machine
SET site = 'Bielefeld'
WHERE machine_id = 'cnc-02';

SELECT changes() AS normalized_rows_changed;

-- STEP 3: UPDATE DENORMALIZED TABLE

UPDATE report_jobpart
SET site = 'Bielefeld'
WHERE machine_id = 'cnc-02';

SELECT changes() AS denormalized_rows_changed;

-- STEP 4: STORAGE COMPARISON

SELECT
    'Normalized' AS design,
    ROUND(SUM(pgsize) / 1024.0, 2) AS storage_kb
FROM dbstat
WHERE name IN ('machine', 'part', 'job', 'job_part')

UNION ALL

SELECT
    'Denormalized',
    ROUND(SUM(pgsize) / 1024.0, 2)
FROM dbstat
WHERE name = 'report_jobpart';

-- STEP 5: DROP INDEX EXPERIMENT

DROP INDEX IF EXISTS ix_report_machine;

EXPLAIN QUERY PLAN
SELECT
    machine_id,
    site,
    technician,
    SUM(part_price) AS cost
FROM report_jobpart
WHERE done_on >= date('2026-03-01')
GROUP BY machine_id, technician;
