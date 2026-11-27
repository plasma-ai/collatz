---
name: theory/g1_tower/L3383_actual_minor_repeated_root/evidence
desc: |
  Rebuild the actual seed 837799 source-minor image and check every
  exact inequality forcing the common double root.
tags: []
sources: []
created: 2026-10-26T15:40:00Z
updated: 2026-10-26T15:47:18Z
---

# theory/g1_tower/L3383_actual_minor_repeated_root/evidence

[[theory/g1_tower/L3383_actual_minor_repeated_root/_index|..]]

[[theory/g1_tower/L3383_actual_minor_repeated_root/evidence/main.py|main.py]]: ...

***

From the repository root run:

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L3383_actual_minor_repeated_root/evidence/main.py
~~~

The default run is the full finite construction. It takes a few seconds
with the project's existing python-flint and SymPy dependencies; all
arithmetic is exact. There is no numerical precision parameter.

The sole retained input, `assets/image_basis.json`, is a coefficient
basis, ordered by powers X^0,...,X^6, for the normalized image of the
fixed seed and grid in the claim. The script reconstructs the orbit
by individual shortcut steps, verifies every bank equation, and
eliminates all intermediate banks. It obtains a saturated kernel
from a unimodular Hermite transformation, interpolates all 924
determinant polynomials, and checks both integral lattice inclusions
against the retained input. It then recomputes the index, both
valuation ideals, the exact sixth root, and both strict inequalities.

The seed-seven image is checked to be zero at order two; the positive
3x-1 and 5x+1 cycles are replayed directly. A deliberately perturbed
retained lattice is checked to fail the equality test. Every check
remains active under `python -O`; no bare assertion supplies evidence.

This proves the stated finite witness at author standing. The
universal norm-range implication is the elementary argument in the
[proof](../_proof.md). No finite sample here proves a bound for
cofinal H1 chains or an infinite integer realization.
