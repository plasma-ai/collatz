---
name: theory/g1_tower/L3468_parity_cylinder_reciprocal_bound/evidence
desc: Exhaustive small automata, exact growth certificates, control parity bijections and forbidden-word bounds.
tags: []
sources: []
created: 2026-10-27T20:00:00Z
updated: 2026-10-27T20:12:53Z
---

# theory/g1_tower/L3468_parity_cylinder_reciprocal_bound/evidence

[[theory/g1_tower/L3468_parity_cylinder_reciprocal_bound/_index|..]]

[[theory/g1_tower/L3468_parity_cylinder_reciprocal_bound/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3468_parity_cylinder_reciprocal_bound/evidence/main.py`
from the repository root. The default complete check takes less than a
second, using the standard library, integer/Fraction arithmetic and the
shared `Checker`. It enumerates the eight depth automata at all lengths
through 14, verifies five rational super-eigenvector certificates and
their counts through 512, and checks all parity classes through length
12 on 3x+1, 3x−1 and 5x+1. It enumerates each forbidden word of length
one through four on prefixes through length ten.

The asymptotic summability arguments are written proofs using actual
distinct integers. Finite enumeration is not their premise. All
obligations remain active under `python -O`; disposable records go to
ignored `output/`. There is no assertion of an H1 integer orbit.
