---
name: theory/models_computation/non_well_founded_loop_exclusion/L5352_arctic_coefficient_bound
desc: "A checked integer trajectory gives a dimension-independent lower bound on max-plus coefficient size relative to the strict margins."
tags: []
sources: []
id: L5352
statement: |
  Let a finite-dimensional affine max-plus binary interpretation with
  affine scalar output have finite value g(n) at every positive integer,
  reading the digits below the leading 1. Suppose every finite initial,
  digit-matrix, digit-constant and output coefficient has absolute value
  at most B>=0. If g(n)-g(T(n))>=delta_e at every even n>=2 and
  >=delta_o at every odd n>=3, where delta_e,delta_o>=0 and T is the
  shortcut 3x+1 map, then 235 delta_e+357 delta_o<=29 B.
  Consequently, for integer coefficients and strict descent on both
  parities, some coefficient has absolute value at least 21. If only the
  even steps are required strict and the odd steps weak, this lower
  bound is 9; with only odd steps strict and even steps weak, it is 13.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T17:58:03Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5352_arctic_coefficient_bound

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5352_arctic_coefficient_bound/_proof|_proof]]: Finite-word weight bounds and the exact trajectory from 63728127.

[[theory/models_computation/non_well_founded_loop_exclusion/L5352_arctic_coefficient_bound/evidence/_index|evidence/]]: Exact integer trajectory and parity counts for the coefficient lower bound.

***

The [proof](_proof.md) compares the accumulated strict margin with the
largest possible interpretation value of a finite word. It uses the exact
trajectory from 63728127 to 1. The obstruction is independent of the
number of coordinates and permits arbitrary sparse supports and signed
weights.

This is a lower bound on a search parameter in the
[[research/models_computation/non_well_founded_loop_exclusion/_index|max-plus loop-exclusion construction]],
not an obstruction to unbounded coefficients or arbitrary finite
dimension. Small coefficient boxes below the stated thresholds cannot
test whether increasing dimension repairs the construction.

## Verification

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5352_arctic_coefficient_bound/evidence/main.py
```

The checker recomputes the positive integer trajectory, its endpoint and
parity counts. The path bound for max-plus interpretations is proved in
the text. Standing is proved, tier 0, without independent review or Lean.

## Roadmap

The stated coefficient bound is complete. It supplies no upper bound
large enough to guarantee a certificate search is exhaustive.
