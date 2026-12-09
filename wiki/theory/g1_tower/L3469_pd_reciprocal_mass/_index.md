---
name: theory/g1_tower/L3469_pd_reciprocal_mass
desc: Backward residue cylinders and the two-fifths pd mass bound make reciprocal mass on pd runs summable under arbitrary H1.
tags: []
sources: []
id: L3469
statement: |
  On any divergent positive shortcut-T orbit satisfying H1, the sum of
  1/T^t(n) over times in present-dominated odd runs is finite. More
  precisely, after a fixed pd exit with all subsequent pd depths at
  least 600 and positive clearances, the number of distinct pd exit
  values y<=X is at most K+64(63/32)^K, where K=ceil(log_3(X+1)),
  apart from the fixed discarded prefix. This exponent is strictly
  below log_3 2. No summability of the intervening non-pd mass or of
  the additive raw-source terms over pd runs is asserted.
status: proved
tier: 0
depends_on: [L1453, L3468]
created: 2026-10-27T20:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3469_pd_reciprocal_mass

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3469_pd_reciprocal_mass/_proof|_proof]]: Weighted reverse words have growth below two per odd letter, and positive integer mantissas transfer exit counting to pd-anchor reciprocals.

[[theory/g1_tower/L3469_pd_reciprocal_mass/evidence/_index|evidence/]]: Exact depth-600 mask growth, weighted reverse-mask counts and backward cylinder identities on three maps.

***

**Standing.** Author-recorded proof, tier 0. No whole L527 conclusion or
strictly weaker keystone certification is claimed.
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 supplies the actual gap inequality]].
[[theory/g1_tower/L3468_parity_cylinder_reciprocal_bound/_index|L3468 supplies the mask automaton and cylinder identities]].
[_proof.md](_proof.md) retains arbitrary shallow gaps. `evidence/main.py`
checks the exact depth-600 constants, small weighted mask counts and
backward cylinders on all words of length at most ten for three maps.

The remaining nonsummable branch must place its mass outside pd runs.
[[theory/g1_tower/L3470_two_sided_cylinder_consumer/_index|L3470 gives a conditional two-sided consumer for that gap and a finite counterexample to uniform endpoint charging]].

## Roadmap

The stated reciprocal summability on present-dominated runs under arbitrary H1 is closed at author standing (tier 0; no independent review or Lean formalization). Bounding reciprocal mass outside pd runs via [[theory/g1_tower/L3470_two_sided_cylinder_consumer/_index|L3470]] and settling the convergent real-source branch remain open.
