DROP TABLE IF EXISTS flat5;

CREATE TABLE flat5 (
    job_id INTEGER,
    machine_id TEXT,
    site TEXT,
    technician TEXT,
    part_no TEXT,
    part_price REAL
);

INSERT INTO flat5 VALUES
(1,'cnc-01','Gütersloh','tech-0','P-0001',6.00),
(1,'cnc-01','Gütersloh','tech-0','P-0002',7.00),
(2,'cnc-02','Gütersloh','tech-1','P-0001',6.00),
(2,'cnc-02','Gütersloh','tech-1','P-0003',8.50),
(3,'cnc-01','Gütersloh','tech-0','P-0003',8.50);

-- UPDATE ANOMALY
UPDATE flat5
SET site = 'Bielefeld'
WHERE job_id = 1 AND part_no = 'P-0001';

SELECT 'UPDATE ANOMALY' AS test;

SELECT job_id, machine_id, site, part_no
FROM flat5
WHERE machine_id = 'cnc-01';

-- INSERT ANOMALY
INSERT INTO flat5
VALUES (NULL,NULL,NULL,NULL,'P-0099',12.50);

SELECT 'INSERT ANOMALY' AS test;

SELECT *
FROM flat5
WHERE part_no = 'P-0099';

-- DELETE ANOMALY
DELETE FROM flat5
WHERE part_no = 'P-0002';

SELECT 'DELETE ANOMALY' AS test;

SELECT COUNT(*) AS remaining_part_records
FROM flat5
WHERE part_no = 'P-0002';
