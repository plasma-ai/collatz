---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection/evidence
desc: Exact primal-dual quotient certificates, complete root-coset enumeration, recurrence and Hankel tests, module content accounting, and formal H1 controls.
tags: []
sources: []
created: 2026-10-26T15:18:47Z
updated: 2026-10-26T15:25:25Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection/evidence/main.py
```

Expected runtime is seconds to a few minutes. The entry point writes no
files, uses existing repository dependencies, and retains its checks
under `python -O`. All verdicts use exact integers or rationals through
the shared Checker. A failed or incomplete enumeration exits with an
error. These are author checks and award no independent-review tier.

The assets contain mathematical inputs, not cached successful output:

- `quotient_*.json`: fourteen integral polynomial lifts, primitive image
  targets, their own exact precision, and rational dual certificates.
  The checker uses the full coefficient constraint matrix to prove each
  quotient minimum; it does not import the optimizer or its module basis.
- `width_*.json`: rational primal and dual witnesses for two complete
  evaluation widths. The checker verifies evaluation one, the minimum
  norm, the dual bound, and exact content in dyadic image approximants.
- `cosets.json`: three actual integer-prefix short root rows and primitive
  lifts. Full kernels, evaluation groups and root sublattices are rebuilt.
  Rational sphere enumeration computes the exact Euclidean minimum in
  each primitive coset and compares it with the forcing threshold.
- `small_quotients.json`: eleven one-dimensional fibers whose continuous
  and integral minima are checked at all relevant breakpoints.
- `root_replacements.json`: two complete module rows whose primitive
  determinant with the old realizer root gives exact nonzero bits 200
  and 201 at the same original integer.
- `recurrences.json`: four integer polynomials whose recurrence intervals,
  immediate failures, coprimality and empty degree-based overlap are checked.

The code reconstructs the 105-point Hankel grid, the burst rank-one
interval, complete online module exchanges, and the formal slow-H1
word. The infinite formal construction and the general quotient theorem
are proved in prose; finite tests do not establish an all-H1 estimate
or realization of an infinite formal word by a positive integer.

`util/exact.py` implements rational sphere enumeration and exact online
module updates. The shared `../../evidence/util/core.py` supplies word,
coefficient-kernel and affine-image arithmetic. No scratch path is used.
