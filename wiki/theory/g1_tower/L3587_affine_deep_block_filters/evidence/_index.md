---
name: theory/g1_tower/L3587_affine_deep_block_filters/evidence
desc: Exact finite calibrations of single-even, paired-even, and bounded-offset affine filters.
tags: []
sources: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:42:33Z
---

# theory/g1_tower/L3587_affine_deep_block_filters/evidence

[[theory/g1_tower/L3587_affine_deep_block_filters/_index|..]]

[[theory/g1_tower/L3587_affine_deep_block_filters/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3587_affine_deep_block_filters/evidence/main.py
```

The single-even check solves depths 2,3 and tests every depth 2 through
30. The paired-even check solves (2,3),(3,4) and tests (4,5),(5,7),
(7,10),(10,15),(15,21). Guarded predecessors are tested at q=2 through 8
and odd cofactors 1,5,11. The bounded-offset test uses slopes 17/32,23/32
with denominator 64 and 8/9 with denominator 18, offsets in [-2,2],
and depths 20,21,22. These finite tests check the formulas and listed
calibrations; the written discreteness proof gives the all-order theorem.
Runtime is a few seconds.

All inputs are constructed deterministically in the retained program.
It uses exact integers and rational arithmetic, has no external data
dependency, writes no result files, and remains effective under Python -O.
