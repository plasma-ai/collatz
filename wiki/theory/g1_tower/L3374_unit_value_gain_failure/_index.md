---
name: theory/g1_tower/L3374_unit_value_gain_failure
desc: "An exact pd positive-integer counterexample to local primitive unit-value gain, with fresh effective precision."
tags: []
sources: []
id: L3374
statement: |
  In the complete full-prefix mixed family restricted to primitive
  unit values Yu+v=2^E with u odd, the convergent positive-three seed
  1179740239 has a pd anchor (t,d)=(35,3), first qualifying witness
  (39,4) of clearance 10 and completed endpoint (44,1).
  Its complete old and new minimum costs are 13528687/617 at E=38
  and 11353665727242820113/2861940681071 at E=45.
  Their paid-ratio gain equals
  15644145908338960986376560549/22112961986145009000372406231<1.
  Both images have gcd one, exact unit value and effective precision E.
  The new cost exceeds 128 times the old cost, so even unpriced quality
  falls. This refutes a universal completed-witness unit-value gain,
  not an eventual estimate under H1.
status: proved
tier: 0
depends_on: ["L3370", "L3372"]
created: 2026-10-27T23:30:00Z
updated: 2026-10-27T23:34:58Z
---

# theory/g1_tower/L3374_unit_value_gain_failure

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3374_unit_value_gain_failure/_proof|_proof]]: An exact pd positive-integer counterexample to local primitive unit-value gain, with fresh effective precision.

[[theory/g1_tower/L3374_unit_value_gain_failure/evidence/_index|evidence/]]: Exact author evidence for L3374, with full-prefix arithmetic and explicit limitations.

***

Author-recorded, tier 0. The [argument](_proof.md) and
[executable author checks](evidence/_index.md) have not been
independently reviewed. No proof of L527 is asserted.

## Roadmap

The local primitive unit-value gain rule is false, including genuine new precision. L3372 retains the initialized additive-loss repair; an actual-H1 cumulative gain estimate is still missing.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/causal_selection/_index|The causal-selection sketch states the role of this result and the remaining actual-H1 arithmetic estimate]].
