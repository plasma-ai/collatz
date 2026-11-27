---
name: theory/g1_tower/L3373_completed_witness_plateau
desc: "Every finite depth threshold admits a genuine pd anchor with completed-witness paid loss and no bonus after charging price."
tags: []
sources: []
id: L3373
statement: |
  For every integer D>=3 there is a convergent positive integer
  3x+1 orbit and a present-dominated anchor of depth D whose first
  qualifying witness has depth D+1 and clearance 3D+1. In the
  complete mixed windows containing all anchors from time zero,
  the root-excluded causal optima before the witness and after its
  completed block have the same primitive image (3,2), up to sign,
  and the same effective precision. The old paid ratio is below
  1/2, the new/old ratio is exactly Pi_old/Pi_new<1, and
  r_new*Pi_new=r_old*Pi_old. Thus no strictly positive uniform
  local bonus follows from such a qualifier, even after charging
  the exact price loss. The orbits vary with D; no H1 orbit is
  asserted and an eventual bank-dependent H1 estimate is not refuted.
status: proved
tier: 0
depends_on: ["L3370", "L3371"]
created: 2026-10-27T23:30:00Z
updated: 2026-10-27T23:34:58Z
---

# theory/g1_tower/L3373_completed_witness_plateau

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3373_completed_witness_plateau/_proof|_proof]]: Every finite depth threshold admits a genuine pd anchor with completed-witness paid loss and no bonus after charging price.

[[theory/g1_tower/L3373_completed_witness_plateau/evidence/_index|evidence/]]: Exact author evidence for L3373, with full-prefix arithmetic and explicit limitations.

***

Author-recorded, tier 0. The [argument](_proof.md) and
[executable author checks](evidence/_index.md) have not been
independently reviewed. No proof of L527 is asserted.

## Roadmap

The universal completed-witness bonus is false even at pd anchors and arbitrarily large finite thresholds. The cumulative H1-specific inequality remains open; L3374 tests the primitive unit-value repair.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/causal_selection/_index|The causal-selection sketch states the role of this result and the remaining actual-H1 arithmetic estimate]].
