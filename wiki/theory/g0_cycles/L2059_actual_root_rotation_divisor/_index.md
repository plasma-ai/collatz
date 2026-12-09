---
name: theory/g0_cycles/L2059_actual_root_rotation_divisor
desc: "Cancellation at the actual arithmetic root bounds return divisors and excludes contracting common-prefix blocks."
tags: []
sources: []
id: L2059
statement: |
  In L2057's setting assume equal block lengths n. Put N=3^n,
  m=min A_i, q=2^m, b_i=A_i-m, h=sum b_i, s_j=sum_(i<j)b_i,
  D=2^h q^k-N^k>0. If all actual numerators equal R and h>0,
  rotate b_0=0, set Q(X)=sum_(j<k)2^s_j X^(k-1-j),
  F(X)=(X-1)Q(X)-(X^k-2^h), d=deg F, C=q^d F(N/q),
  P=q^(k-1)Q(N/q). Then 0<=d<=k-2, C>0,
  (N-q)P=q^(k-d)C-D, gcd(D,P)|C, and an integral source requires
  D/gcd(D,C)|(B+1)R. If q>N, no integral source exists.
  For unequal R_i, instead put u=min_i 2^b_i R_(i+1)/R_i=s/t in lowest
  terms, rotate an attainer to zero, Q(X)=sum R_j 2^s_j X^(k-1-j),
  F=(tX-s)Q-t R_0(X^k-2^h). When F is nonzero, its coefficients are
  nonnegative, d<=k-2, and (tN-sq)P=q^(k-d)C-t R_0 D.
  Then gcd(D,P)|C and integrality requires D/gcd(D,C)|(B+1).
  If N/q<=s/t and q^2>(B+1)t R_0, that source is excluded.
status: proved
tier: 0
depends_on: [L2057]
created: 2026-10-26T13:00:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L2059_actual_root_rotation_divisor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2059_actual_root_rotation_divisor/_proof|_proof]]: Proof of L2059: Cancellation at the actual arithmetic root bounds return divisors and excludes contracting common-prefix blocks.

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
