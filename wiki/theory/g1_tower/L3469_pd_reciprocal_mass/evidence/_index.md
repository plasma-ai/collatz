---
name: theory/g1_tower/L3469_pd_reciprocal_mass/evidence
desc: Exact depth-600 mask growth, weighted reverse-mask counts and backward cylinder identities on three maps.
tags: []
sources: []
created: 2026-10-27T20:00:00Z
updated: 2026-10-27T20:12:53Z
---

# theory/g1_tower/L3469_pd_reciprocal_mass/evidence

[[theory/g1_tower/L3469_pd_reciprocal_mass/_index|..]]

[[theory/g1_tower/L3469_pd_reciprocal_mass/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3469_pd_reciprocal_mass/evidence/main.py`
from the repository root. The complete check takes less than a second.
It uses standard-library exact integers and fractions, the L3468
automaton helper and `Checker`. It verifies the rational depth-600
constants, automaton counts through 1500, every eligible mask at depths
two through four and lengths through fifteen, and both affine residue
identities on all words through length ten for 3x+1, 3x−1 and 5x+1.

The infinite pd-exit count and reciprocal summability rest on the
written proof. No actual H1 orbit is sampled. Checks remain active
under optimized Python, and regenerated products go to ignored `output/`.
