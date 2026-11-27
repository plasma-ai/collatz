---
name: theory/spine_potential/L8950_three_defect_flight_contraction
desc: "Refuted contraction across three consecutive positive-defect flights, witnessed on the exact orbit of 703."
tags: []
sources: []
id: L8950
statement: |
  For D and w of L8948, take four consecutive positive-defect edges x_i->z_i=T(x_i), i=0,1,2,3, along an actual positive shortcut orbit, with t steps from z_0 to z_3 and no other positive defect between the four edges. Then lambda_t(z_0)w(z_0)/w(z_3)<=1.
status: refuted
tier: 0
depends_on: [L8948]
created: 2026-10-28T00:00:00Z
updated: 2026-10-31T20:24:32Z
---

# theory/spine_potential/L8950_three_defect_flight_contraction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8950_three_defect_flight_contraction/_refutation|_refutation]]: Refuted contraction across three consecutive positive-defect flights, witnessed on the exact orbit of 703. Proof scope and boundary accounting.

***

The [[theory/spine_potential/L8948_eligible_packet_retirement/_index|eligible comparator]] defines the exact positive defects. On the orbit of 703, the four consecutive edges are 18296->9148, 43982->21991, 75248->37624 and 18812->9406. Their normalized three-flight coefficient exceeds one. This refutes that fixed block closure, not longer or adaptive blocks, the packet identity, or the open PACKET norm.

## Roadmap

The counterexample refutes the stated three-flight closure at author scope, and nothing remains open for it. The [[research/spine_potential/late_source_green/packet_envelope/failed_closures|failed closures]] record what a block-closure repair must evade; the open PACKET norm is not refuted.

## Verification

Author-recorded, tier 0. The [refutation](_refutation.md) gives the complete argument at the stated scope. The [[research/spine_potential/late_source_green/packet_envelope/evidence/_index|exact evidence]] replays the finite controls and certificates; these do not prove any open global norm. No independent review or Lean warrant is asserted.
