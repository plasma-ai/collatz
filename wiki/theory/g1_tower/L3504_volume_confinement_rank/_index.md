---
name: theory/g1_tower/L3504_volume_confinement_rank
title: Volume and confinement do not force cheap rank
desc: A three-dimensional rectangular lattice body has large volume excess and bank confinement but only one cheap direction.
tags: []
sources: []
id: L3504
statement: |
  For every D>=1, full lattice Lambda in the real polynomials of degree
  at most D, symmetric convex body K, and positive integer N, suppose
  every point of Lambda intersect K vanishes at N and
  X=vol(K)/(2^(D+1) det(Lambda))>1. Then Lambda intersect K contains
  D linearly independent polynomials vanishing at N.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T09:17:05Z
updated: 2026-12-09T08:08:24Z
---

# Volume and confinement do not force cheap rank

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3504_volume_confinement_rank/_proof|_proof]]: Explicit successive minima separate small product from individually cheap directions.

***

The [counterexample](_proof.md) is author-recorded at tier 0. It refutes
this geometric inference. It does not assert an obstruction for bodies
with additional, unproved Collatz-specific structure.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/limits|source-cost discussion]] uses this failure to keep volume,
individual minima and literal lift costs distinct. Its
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/evidence/_index|evidence]] checks the exact constants.

## Roadmap

The stated refutation of the volume-confinement rank inference is closed at author standing (tier 0; no independent review or Lean formalization). Developing source-cost bounds that incorporate Collatz-specific structure in [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/limits|the compressed-sources limits discussion]] remains open.
