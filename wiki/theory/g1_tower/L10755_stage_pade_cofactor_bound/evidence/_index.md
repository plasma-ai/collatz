---
name: theory/g1_tower/L10755_stage_pade_cofactor_bound/evidence
desc: Exact finite stage, Padé, root, block and spectral-control checks with their scope retained.
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:07:11Z
---

# theory/g1_tower/L10755_stage_pade_cofactor_bound/evidence

[[theory/g1_tower/L10755_stage_pade_cofactor_bound/_index|..]]

[[theory/g1_tower/L10755_stage_pade_cofactor_bound/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L10755_stage_pade_cofactor_bound/evidence/main.py`
from the repository root. Runtime is about several seconds in the repository
environment. Exact integer and rational calculations use python-flint and
the shared Checker; checks remain active under `python -O`.

The driver recomputes the complete stage source, adjacent Padé pairs at
k=2,3,4, their nonzero cross monomial and original-bank forms, full integer
gcds, exact dyadic valuations and finite margin signs. It also checks the
singular k=1 case, the three-block and Schur identities, finite-field
correlation and determinant controls at r=2,4,6, both offset signs,
multiplier five and the actual admissible cycle roots including seed seven.
All inputs are generated from their explicit mathematical definitions.

These are finite author checks. The all-order cofactor estimate rests on
the proof, and the cofinal normality premise remains unproved. The driver
does not claim an independent review or an all-H1 supplier.
