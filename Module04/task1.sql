PRAGMA foreign_keys = ON;
.headers on
.mode column
.echo on

-- Valid data
INSERT INTO sensor VALUES
(1,'cnc-01','temp_c','degC'),
(2,'cnc-01','vib_rms','mm/s');

INSERT INTO reading(sensor_id,ts,value,interval_s)
VALUES (1,'2026-03-01 08:00:00',41.5,1);

-- Domain integrity
INSERT INTO reading(sensor_id,ts,value,interval_s)
VALUES (1,'2026-03-01 08:00:01',9000,1);

-- STRICT typing
INSERT INTO reading(sensor_id,ts,value,interval_s)
VALUES (1,'2026-03-01 08:00:02','hot',1);

-- Referential integrity
INSERT INTO reading(sensor_id,ts,value,interval_s)
VALUES (99,'2026-03-01 08:00:03',40,1);

-- Entity integrity
INSERT INTO sensor VALUES
(3,'cnc-01','temp_c','degC');

-- Generated column verification
SELECT * FROM reading;
