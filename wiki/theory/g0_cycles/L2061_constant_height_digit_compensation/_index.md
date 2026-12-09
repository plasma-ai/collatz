---
name: theory/g0_cycles/L2061_constant_height_digit_compensation
desc: "Small integer numerator digits exclude equal-denominator sum returns without a bound on count or order."
tags: []
sources: []
id: L2061
statement: |
  Let k>=2, q=2^m>N=3^n, h=B+1 with B=2^H, and
  R_i=R_0+delta*d_i with delta>0, integer digits d_i, min d_i=0,
  max d_i=L>0. Put L_k=(q^k-N^k)/(q-N), g=gcd(delta,L_k).
  If q>g h L, no cyclic integral solution of qS_(i+1)=N S_i+h R_i
  exists. Consequently no L2057 source with these equal block lengths and
  totals exists. In particular, with all other normal letters one, two
  prefixes obtained by moving one normal 2 across an adjacent normal 1
  are excluded in every nonconstant cyclic order whenever q>N and their
  final reversals are legal. Odd k is not required for the auxiliary lemma.
status: proved
tier: 0
depends_on: [L2057]
created: 2026-10-26T13:00:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L2061_constant_height_digit_compensation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2061_constant_height_digit_compensation/_proof|_proof]]: Proof of L2061: Small integer numerator digits exclude equal-denominator sum returns without a bound on count or order.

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
