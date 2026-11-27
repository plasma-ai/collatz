---
name: theory/g1_tower/L3467_pd_anchor_height_growth
desc: On an alleged H1 integer orbit, the maximum anchor height divided by elapsed time tends to infinity at pd exits.
tags: []
sources: []
id: L3467
statement: |
  Let a divergent positive shortcut-T orbit satisfy H1. If E_j are its
  successive sufficiently late pd exits and X_j is the maximum integer
  value at any run anchor before E_j, then X_j/E_j tends to infinity.
  The conclusion is asserted at pd exits, not at every time.
status: proved
tier: 0
depends_on: [L1453]
created: 2026-10-27T20:00:00Z
updated: 2026-10-27T20:12:53Z
---

# theory/g1_tower/L3467_pd_anchor_height_growth

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3467_pd_anchor_height_growth/_proof|_proof]]: Distinct anchor integers bound total high valuation, contradicting linear anchor height at successive pd exits.

[[theory/g1_tower/L3467_pd_anchor_height_growth/evidence/_index|evidence/]]: Exact valuation-tail counts and bounded and critical formal multiplier schedules.

***

**Standing.** Author-recorded proof, tier 0. Distinct values of one positive
integer orbit, rather than formal parity words, supply the counting bound.
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 supplies the two-fifths pd mass between exits]].
The proof is in [_proof.md](_proof.md). `evidence/main.py` checks the exact
valuation count and two explicitly defined formal schedules; it proves no
infinite integer realization. The stronger all-deep restriction is
[[theory/g1_tower/L3468_parity_cylinder_reciprocal_bound/_index|L3468]].
