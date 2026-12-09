---
name: theory/g0_cycles/L2058_constant_height_mixed_motif_exclusion
desc: "Mixed repetitions of the three negative integer-cycle motifs cannot form a positive constant-height source at H>=5."
tags: []
sources: []
id: L2058
statement: |
  In L2057's setting let H>=5. For each block independently choose
  q_i in {1,5,17} and r_i>=0. Let v_1=(1), v_5=(1,2), and
  v_17=(1,1,1,2,1,1,4). If every block is v_(q_i)^r_i followed
  by a reversal rho_i>=H+1, no positive ordinary-integer source exists.
  The odd reversal count and the sequence of motif types are unrestricted.
status: proved
tier: 0
depends_on: [L2057]
created: 2026-10-26T13:00:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L2058_constant_height_mixed_motif_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2058_constant_height_mixed_motif_exclusion/_proof|_proof]]: Proof of L2058: Mixed repetitions of the three negative integer-cycle motifs cannot form a positive constant-height source at H>=5.

***

The [proof](_proof.md) establishes precisely the statement in the card.

**Dependency roles.** [[theory/g0_cycles/L2057_constant_height_digital_clock/_index|L2057 supplies the actual block coordinates, source bound and digital clocks]].



**Verification.** Author-recorded, tier 0. Neither the complete argument nor
its statement has independent adversarial verification. The shared
[[research/g0_cycles/global_large_reversal_returns/evidence/_index|exact evidence page]] identifies the finite
checks, arithmetic model and replay command. Those checks corroborate the
displayed proof; they are not an exhaustive proof of its unbounded scope.

## Roadmap

There is no open obligation within the stated hypotheses. The
[[research/g0_cycles/global_large_reversal_returns/_index|full constant-height ordinary-source exclusion]] remains
open beyond the families and conditional criteria proved here. No
whole-pillar or independently confirmed keystone conclusion is asserted.
