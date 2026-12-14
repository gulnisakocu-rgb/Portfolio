# Module 6b — Final Project Ticket

## Candidate: CubeSat Health Monitoring

**Person:** A satellite operations engineer responsible for
monitoring the health of a CubeSat.

**Problem:** The engineer needs to identify abnormal sensor
readings before they develop into critical satellite failures.

**First query:** Which sensor readings exceeded their defined
normal operating ranges during the last 24 hours?

**Data source:** A reproducible Python generator will create
timestamped CubeSat sensor readings, including temperature,
battery voltage and deliberately injected anomalies.

**Proposed implementation:** SQLite will store sensor readings,
sensor definitions and anomaly thresholds. SQL queries will
identify abnormal measurements, and a dashboard will compare
normal and abnormal operating conditions.
