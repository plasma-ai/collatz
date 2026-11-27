---
name: theory/g1_tower/L12298_native_source_root_division/evidence
title: Exact native root-division and literal-control evidence
desc: Complete integer-image reconstruction and coefficient replay for fixed and joint quotients, direct elimination, cumulative transport and formal checkpoint controls.
tags: []
sources: []
created: 2026-10-29T18:45:00Z
updated: 2026-10-29T18:56:00Z
---

# Exact native root-division and literal-control evidence

[[theory/g1_tower/L12298_native_source_root_division/_index|..]]

[[theory/g1_tower/L12298_native_source_root_division/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L12298_native_source_root_division/evidence/main.py
```

The entry point checks the same finite domain with `--quick` or under
`python -O`. It uses explicit checks that remain active with optimization,
integer HNF and exact rational arithmetic. No lattice search or scratch
input is required. All images use ordinary increasing powers of \(X\).

- `assets/source_root.json` retains one actual source, its literal prefix,
  the full image basis, every coefficient of the prescribed root tuple,
  its exact quotient and an attaining integral lift, the rational
  complete-fiber lower bound, and both complete jointly selected tuples.
  The checker rebuilds the full native integer kernel by a verified
  unimodular Hermite transformation and recomputes its complete image.
- `assets/elimination.json` retains four complete pairs, their root-module
  decompositions, the integral elimination polynomial and its removed
  full coefficient content. The checker pays the actual contact lost
  on removing a common power of \(z\), and checks the original images
  with the least scale clearing all polynomial degrees.
- `assets/cumulative.json` retains the complete exit62/source63 tuple
  and its cumulative-power transform. The checker reconstructs both
  literal prefixes and verifies every transformed coefficient, the paid
  contact, original values and unchanged odd content.

Both native cycle controls are reconstructed without input files. The
first 64 terms of the two infinite formal families of
[[theory/g1_tower/L12299_literal_h1_approximation_controls/_index|L12299]]
are generated from their formulas. Their exact anchor inequalities,
reduced truncation denominators, two-adic precision and real mass windows
are checked. The infinite claims follow from their prose proof, not from
this finite sample.

The finite claims supported are
[[theory/g1_tower/L12298_native_source_root_division/_index|the fixed-fiber and joint-quotient comparison]]
and the explicit examples in
[[research/spine_potential/g1_tower_kill_l527/native_root_repairs|the root-repair analysis]].
No optimality of a retained lift, cofinal price bound, actual divergent
H1 source or solution of L527 is asserted. There is no dependency on
L10463 or its unrederived L6000 premise.
