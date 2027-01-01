# Module 02 – Entity-Relationship Modelling

## Learning Goals

- Analyze legacy databases and identify data quality problems.
- Understand data contracts and relational schemas.
- Identify primary keys and relationships between tables.
- Transform inconsistent data into a structured database.


## Overview

This module focuses on relational database design,
ER modelling, cardinalities, normalization and
referential integrity.

## Task A – Research and Legacy Schema Analysis

I studied the following concepts:

- Entities, attributes and relationships
- Crow's Foot notation
- Enhanced ER models
- Natural and surrogate keys
- First Normal Form (1NF)
- Foreign key constraints

I analysed a legacy maintenance database and
investigated duplicate records, orphan records
and normalization problems.

The detailed research, LLM prompts, verification
queries and references are documented in the study log.

[Study Log – Task A](study-log.md#task-a)

## Task B – ER Modelling

I prepared four ER sketches to demonstrate
different database relationships.

### One-to-One: Machine and Nameplate

![One-to-One](diagram1.png)

### One-to-Many: Machine and Sensor

![One-to-Many](diagram2.png)

### Many-to-Many: Work Order and Part

![Many-to-Many](diagram3.png)

### Maintenance Job, Machine and Technician

![Maintenance Job](diagram4.png)

## SQL Implementation and Evidence

- [Legacy Database Setup](setup_legacy.sql)
- [SQL Proof](task-b-proof.sql)
- [SQL Test Results](outputs/task-b-proof.txt)
- [Complete Study Log](study-log.md)

## Pod Discussion

I could not attend the module's class.
Therefore, the pod discussion was not completed.

## Reflection

[Reflection 02](../Reflections/ref02.md)

## Task Pod and Collaboration

Our Task Pod consists of four members:

- [Gülnisa Koçu](https://github.com/gulnisakocu-rgb/Portfolio)
- [Asmin Metin](https://github.com/asminmetin/databases-portfolio)
- [Asım Arman Erdoğan](https://github.com/asimarmanerdogan-crypto/Databases2026)
- [Habiba Aladdin Darwish](https://github.com/Habiba-AladdinDarwish/Darwish_Databases_C2026)

The portfolios document our respective work and learning progress.
