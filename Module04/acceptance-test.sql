.bail off
.headers on
.mode column

.print '1. Unconstrained Table'

CREATE TABLE t(sensor_id INTEGER, metric TEXT, value REAL);

INSERT INTO t VALUES (1,'temp_c',9000);
INSERT INTO t VALUES (1,'temp_c','hot');
INSERT INTO t VALUES (2,'bogus',-500);

SELECT * FROM t;

.print '2. Constrained Table'

CREATE TABLE t_strict(
    sensor_id INTEGER PRIMARY KEY,
    metric TEXT NOT NULL CHECK(metric IN ('temp_c','vib_rms','spindle_load')),
    value REAL CHECK(value BETWEEN -273.15 AND 5000)
) STRICT;

.print 'Test 1 - Impossible temperature'
INSERT INTO t_strict VALUES (1,'temp_c',9000);

.print 'Test 2 - Invalid data type'
INSERT INTO t_strict VALUES (1,'temp_c','hot');

.print 'Test 3 - Invalid metric'
INSERT INTO t_strict VALUES (2,'bogus',-500);

.print 'Test 4 - Valid reading'
INSERT INTO t_strict VALUES (1,'temp_c',41.5);

.print 'Test 5 - Duplicate primary key'
INSERT INTO t_strict VALUES (1,'temp_c',42);

.print 'Test 6 - NULL value'
INSERT INTO t_strict VALUES (3,'temp_c',NULL);

.print 'Test 7 - Plausible but potentially wrong value'
INSERT INTO t_strict VALUES (4,'temp_c',45);

.print 'Final Results'
SELECT * FROM t_strict;
