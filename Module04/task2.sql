PRAGMA foreign_keys = ON;
.headers on
.mode column

CREATE UNIQUE INDEX IF NOT EXISTS
ux_reading_sensor_ts
ON reading(sensor_id, ts);

.print 'Before UPSERT'

SELECT sensor_id, ts, value FROM reading
WHERE sensor_id = 1;

INSERT INTO reading(sensor_id, ts, value, interval_s)
VALUES (1,'2026-03-01 08:00:00',41.7,1)
ON CONFLICT(sensor_id, ts)
DO UPDATE SET value = excluded.value;

.print 'After UPSERT'

SELECT sensor_id, ts, value FROM reading
WHERE sensor_id = 1;

.print 'Row count'

SELECT COUNT(*) AS row_count FROM reading
WHERE sensor_id = 1
AND ts = '2026-03-01 08:00:00';
