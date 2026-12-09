---
name: theory/g0_cycles/L2056_constant_height_one_run_exclusion
desc: "No positive constant-height source has at most one normal run of ones in each reversal block."
tags: []
sources: []
id: L2056
statement: |
  In L2057's positive ordinary-integer source, suppose every reversal block
  has the form P_i,1^(m_i),Q_i,rho_i, where m_i>=0 and every letter of
  P_i and Q_i is at least two (either word may be empty). Then no such
  source exists, for every H>=1 and every odd reversal count k.
status: proved
tier: 0
depends_on: [L2057]
created: 2026-10-26T13:00:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L2056_constant_height_one_run_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2056_constant_height_one_run_exclusion/_proof|_proof]]: Proof of L2056: No positive constant-height source has at most one normal run of ones in each reversal block.

***

The [proof](_proof.md) establishes precisely the statement in the card.

**Dependency roles.** [[theory/g0_cycles/L2057_constant_height_digital_clock/_index|L2057 supplies the actual block coordinates, source bound and digital clocks]].

This contains the all-one-prefix and sorted-prefix families, at arbitrary height and count. A source outside its scope must have a block with at least two separated nonempty runs of normal ones.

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
