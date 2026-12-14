-- MODULE 05 — ROUND 4
-- Normalized vs. Denormalized Benchmark

DROP TABLE IF EXISTS report_jobpart;

-- STEP 1: CREATE DENORMALIZED TABLE

CREATE TABLE report_jobpart AS
SELECT
    j.job_id,
    m.machine_id,
    m.site,
    j.technician,
    jp.part_no,
    p.part_price,
    j.done_on
FROM job j
JOIN machine m
    ON m.machine_id = j.machine_id
JOIN job_part jp
    ON jp.job_id = j.job_id
JOIN part p
    ON p.part_no = jp.part_no;

CREATE INDEX ix_report_machine
ON report_jobpart(machine_id);

-- STEP 2: CHECK ROW COUNTS

SELECT
    (SELECT COUNT(*) FROM job_part) AS normalized_rows,
    (SELECT COUNT(*) FROM report_jobpart) AS denormalized_rows;

-- STEP 3: NORMALIZED QUERY PLAN

EXPLAIN QUERY PLAN
SELECT
    m.machine_id,
    m.site,
    j.technician,
    SUM(p.part_price) AS cost
FROM job j
JOIN machine m ON m.machine_id = j.machine_id
JOIN job_part jp ON jp.job_id = j.job_id
JOIN part p ON p.part_no = jp.part_no
WHERE j.done_on >= date('2026-03-01')
GROUP BY m.machine_id, j.technician;

-- STEP 4: DENORMALIZED QUERY PLAN

EXPLAIN QUERY PLAN
SELECT
    machine_id,
    site,
    technician,
    SUM(part_price) AS cost
FROM report_jobpart
WHERE done_on >= date('2026-03-01')
GROUP BY machine_id, technician;
