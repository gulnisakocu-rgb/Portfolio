# Reflection 02 – Entity-Relationship Modelling

## What I learned

In this module, I learned how to design relational
databases using entities, attributes, relationships,
and cardinalities.

I explored Crow's Foot notation, natural and surrogate
keys, foreign keys, and First Normal Form (1NF).

## Practical Work

I analysed a legacy maintenance database containing
machines, parts, and maintenance jobs.

I investigated potential problems such as:

- Duplicate part numbers
- Orphan records
- Missing foreign key constraints
- Multiple values stored in a single column

I also prepared four ER sketches:

- One-to-one: Machine and Nameplate
- One-to-many: Machine and Sensor
- Many-to-many: Work Order and Part
- Maintenance Job, Machine and Technician

## Main Takeaways

A database can suggest relationships without actually
enforcing them.

Primary keys, foreign keys, unique constraints and
normalization are essential for reliable database design.

I learned that many-to-many relationships should be
implemented using junction tables.

## Challenges

One challenging aspect was distinguishing between
entities and attributes and understanding when a
separate entity is necessary.

Another important challenge was understanding the
difference between observing relationships in existing
data and enforcing them through database constraints.

## Support and Feedback

I used online references and AI assistance to understand
database concepts and verify explanations.

I could not attend the module's class, so the pod
discussion was not completed.

## Evidence

- [Study Log](../Module02/study-log.md)
- [SQL Proof](../Module02/task-b-proof.sql)
- [SQL Output](../Module02/outputs/task-b-proof.txt)
