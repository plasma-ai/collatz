---
name: theory/wall/wallb/d4_d5/L251_stabilization_terrain_closure/evidence
desc: |
  Machine evidence for L251: Wieferich depths and LTE exact
  minimality; kernel containment and constant quotient order above
  the stall; one-decision constancy; the stall cut on both faces;
  the j-independent Corollary T reduction; both Wieferich verdicts;
  fence-interior consistency to 3511^9; the 96-cell terrain
  re-derivation from the level-1 decision. ~0.1 s quick and full.
tags: []
sources: []
created: 2026-07-24T03:17:48Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d4_d5/L251_stabilization_terrain_closure/evidence

[[theory/wall/wallb/d4_d5/L251_stabilization_terrain_closure/_index|..]]

[[theory/wall/wallb/d4_d5/L251_stabilization_terrain_closure/evidence/main.py|main.py]]: ...

***

The suite `main.py` (15 checks) covers every load-bearing
numeric of the statement: Theorem S legs (a)-(d) with exact order
minimality, Corollary T on both tracks, the two Wieferich
verdicts, the fence-interior direct evaluations at moduli up to
3511^9, and the 96-cell closure re-derivation at
q in {3, 5, 7, 9, 25, 27}, r <= 8, both signs. Membership tests
use the unique-subgroup criterion in the cyclic groups (Z/p^k)*.
Exact integer arithmetic throughout; no JSON side outputs.
Runtimes: ~0.1 s in --quick (LTE caps k = 6/4, fence pairs
without (3, 3)) and ~0.1 s in default/full mode (k = 8/6, all six
fence pairs). The frozen predecessor suite also carried threshold
checks belonging to another genre row (the t-cap surface); those
are NOT this claim's surface and are omitted here for scope
honesty.
