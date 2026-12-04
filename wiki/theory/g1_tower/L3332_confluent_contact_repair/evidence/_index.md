---
name: theory/g1_tower/L3332_confluent_contact_repair/evidence
desc: Exact initial-jet reconstruction checks multiplicities through twenty, complete confluent content and original-bank margins in both controls.
tags: []
sources: []
created: 2026-10-29T02:19:46Z
updated: 2026-12-04T02:12:50Z
---

# theory/g1_tower/L3332_confluent_contact_repair/evidence

[[theory/g1_tower/L3332_confluent_contact_repair/_index|..]]

[[theory/g1_tower/L3332_confluent_contact_repair/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g1_tower/L3332_confluent_contact_repair/evidence/main.py`.
The checker uses exact integers and python-flint rationals, and normally
takes seconds. It remains effective under optimized Python.

Inputs are the first two pairs in the existing retained
`short_space_4.json` and `short_space_5.json` assets of the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/evidence/_index|short-space evidence]].
Their coefficients and contact equations are rechecked. Deterministic
formulas construct defects of orders1,2,5,20 for a=3,5, a large
second-jet example, and nontrivial denominator examples of orders2,5,20.
The checker derives each repaired pair from its initial jets and full
coefficient gcd, then compares it with the independent algebraic formula.
Constructed pairs can have higher grade than the seed pair; their bank
forms use that actual grade.

For the order-twenty denominator example, both signs of three and
the positive five-map control use the entire original prefix and
the complete specialized coefficient gcd. No rationality is assumed
for an auxiliary source. Small exact tests also cover coordinate
content and the two-row simultaneous-cancellation obstruction.
These examples certify the finite identities; no universal short-space
height estimate or proof of L527 follows from them.
