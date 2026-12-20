## Task 7 — ZSTD Compression

I compared the storage size of the original Parquet file
with a ZSTD-compressed version.

### Results

| Measurement | Result |
|---|---|
| Original Parquet | 2.40 MB |
| ZSTD Parquet | 1.41 MB |
| Storage reduction | 41.26% |

### Observation

ZSTD compression reduced the Parquet file size by 41.26%.

This demonstrates that columnar storage combined with
compression can significantly reduce storage requirements
for analytical datasets.

The compressed file contains the same data while requiring
less storage space.


## Verified experimental evidence


- [Corrected race](outputs/race-verified.txt)
- [Query plan](outputs/plan-results.txt)
- [Boundary test](outputs/boundary-results.txt)

The original boundary test uses different transaction
behavior for inserts. Its results describe this test
configuration, not a fully controlled engine comparison.
