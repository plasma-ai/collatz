---
name: theory/g1_tower/L3888_balanced_reciprocal_divisor
desc: Balanced products of reciprocal differences erase source dependence; a finite source mark retains a shifted pole with its own precision cost.
tags: []
sources: []
id: L3888
statement: |
  For distinct rational poles Q_i set R_i(X)=1/(X+Q_i) and
  Delta_ij=R_i-R_j for i<j. Given integer edge exponents a_ij and
  integer vertex exponents r_i, the nonzero rational function
  product Delta_ij^a_ij product R_i^r_i is independent of X if and
  only if r_i+sum_(j adjacent i) a_ij=0 for every vertex.
  For four increasing compatible poles with v2(Q_j-Q_i)=N_i,
  chi=Delta_01 Delta_23/(Delta_02 Delta_13) equals
  (Q_1-Q_0)(Q_3-Q_2)/((Q_2-Q_0)(Q_3-Q_1)) and has valuation N_2-N_1.
  If v2(M+Q_i)=N_i, a fixed nonzero integer shift u has
  v2(M+Q_i+u)=v2(u) once N_i>v2(u); preserving exactly N_i
  requires v2(u)>N_i. A marked shifted pole therefore does not inherit
  late original-source precision for free.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:33:20Z
updated: 2026-10-28T01:45:38Z
---

# theory/g1_tower/L3888_balanced_reciprocal_divisor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3888_balanced_reciprocal_divisor/_proof|_proof]]: Balanced products of reciprocal differences erase source dependence; a finite source mark retains a shifted pole with its own precision cost.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md)
has no independent whole-statement review or formal warrant. No
whole-target conclusion or strictly weaker keystone is asserted.

**Significance.** This decides a stated construction step in the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/_index|original-source reciprocal proof sketch]],
while retaining its ordinary-source and cofinal gaps.

**How to verify.** Read the complete proof and its scope qualifications.
From the repository root run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/evidence/main.py`.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/evidence/_index|exact finite controls]]
exercise the algebra and named witnesses; infinite statements rest on
the written argument, not on finite testing.

## Roadmap

The divisor criterion and shifted-source precision test are proved. Orbit-selected arithmetic of a source-free word invariant, or a directly certified different source congruence, remains possible.
