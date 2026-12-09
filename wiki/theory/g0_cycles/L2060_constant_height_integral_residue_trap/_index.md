---
name: theory/g0_cycles/L2060_constant_height_integral_residue_trap
desc: "A common integral residue traps odd affine returns, including expanding and unequal blocks."
tags: []
sources: []
id: L2060
statement: |
  Let k be odd and U_i nonzero odd integers forming a cyclic solution
  U_(i+1)=t_i-lambda_i U_i, where t_i,lambda_i>0. Suppose all U_i
  share one residue modulo a power Q of two, and put T=max t_i.
  If T<Q and max_i((1+lambda_i)T-t_i)<Q, all U_i are the same positive
  integer. In L2057's source this excludes words for which those inequalities
  hold and the numbers (B-1)R_i/(3^n_i+2^A_i) are not one common positive integer.
  For equal n and R, m=min A_i, q=2^m, N=3^n, C=(B-1)R,
  the conditions C<q^2 and NC<q^3 suffice and force all A_i equal;
  9^n<=2^(2m+n) is a sufficient actual-prefix condition.
  In particular nonconstant totals are impossible if every block has one
  common normal prefix P_0,1^j,P_1,1^s,P_2 with j,s>=1, P_1 nonempty,
  and all letters of the P_l at least two. The count and height are unrestricted.
status: proved
tier: 0
depends_on: [L2057]
created: 2026-10-26T13:00:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L2060_constant_height_integral_residue_trap

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2060_constant_height_integral_residue_trap/_proof|_proof]]: Proof of L2060: A common integral residue traps odd affine returns, including expanding and unequal blocks.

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
