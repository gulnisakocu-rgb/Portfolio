# Module 05 — Normalization vs. Denormalization

## Learning Goals

- Identify functional dependencies and candidate keys.
- Understand normalization from 1NF to 3NF.
- Demonstrate insertion, update and deletion anomalies.
- Compare normalized and denormalized database designs.
- Measure query performance, storage and update costs.


## Coursework
- [Functional dependencies and ER models](normalization-notes.md)
- [SQL anomalies](round2-anomalies.sql)
- [Database setup](round3-build.sql)
- [Benchmark](round4-timings.py)
- [Storage and update costs](round5-cost.sql)
- [Recommendation](recommendation-memo.md)
- [Results](outputs/)
- [Reflection](../Reflections/ref05.md)


## Repeated benchmark


- [With index](outputs/benchmark-indexed.txt)
- [Without index](outputs/benchmark-no-index.txt)

The repeated benchmark uses an isolated database copy.

## Task Pod and Collaboration

Our Task Pod consists of four members:

- [Gülnisa Koçu](https://github.com/gulnisakocu-rgb/Portfolio)
- [Asmin Metin](https://github.com/asminmetin/databases-portfolio)
- [Asım Arman Erdoğan](https://github.com/asimarmanerdogan-crypto/Databases2026)
- [Habiba Aladdin Darwish](https://github.com/Habiba-AladdinDarwish/Darwish_Databases_C2026)

The portfolios document our respective work and learning progress.

## Benchmark Summary

| Configuration | Normalized | Denormalized | Speedup |
|---|---:|---:|---:|
| Indexed | 48.407 ms | 42.314 ms | 1.14x |
| Without reporting index | 49.838 ms | 36.612 ms | 1.36x |

Both repeated benchmarks returned 350 result rows and passed the data consistency check.

Updating a machine location affected 1 normalized row versus 4,000 denormalized rows.

See [storage and update evidence](outputs/round5-results.txt).


## Visual Evidence

Visualizations based on documented experimental results.

![Normalization vs. Denormalization](pictures/normalization-performance.svg)

![Storage Requirements](pictures/storage-comparison.svg)

![Update Cost Comparison](pictures/update-cost.svg)
