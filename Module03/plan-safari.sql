-- Pod Study Task A: Plan Safari

DROP INDEX IF EXISTS ix_job_tech;

.print 'SQLite Version'
SELECT sqlite_version();

-- Predictions before creating the index:
-- Query 1: SCAN maint_job
-- Query 2: SCAN machine (unless already indexed)
-- Query 3: SCAN maint_job

.print 'BEFORE INDEX - Query 1'

EXPLAIN QUERY PLAN
SELECT * FROM maint_job
WHERE technician = 'Beier';

.print 'BEFORE INDEX - Query 2'

EXPLAIN QUERY PLAN
SELECT * FROM machine
WHERE machine_name = 'cnc-02';

.print 'BEFORE INDEX - Query 3'

EXPLAIN QUERY PLAN
SELECT * FROM maint_job
WHERE technician LIKE '%ei%';

CREATE INDEX ix_job_tech ON maint_job(technician);

.print 'AFTER INDEX - Query 1'

EXPLAIN QUERY PLAN
SELECT * FROM maint_job
WHERE technician = 'Beier';

.print 'AFTER INDEX - Query 2'

EXPLAIN QUERY PLAN
SELECT * FROM machine
WHERE machine_name = 'cnc-02';

.print 'AFTER INDEX - Query 3'

EXPLAIN QUERY PLAN
SELECT * FROM maint_job
WHERE technician LIKE '%ei%';

.print 'NEGATIVE RESULT - Function-wrapped column'

EXPLAIN QUERY PLAN
SELECT * FROM maint_job
WHERE LOWER(technician) = 'beier';
