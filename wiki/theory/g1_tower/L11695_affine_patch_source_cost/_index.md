---
name: theory/g1_tower/L11695_affine_patch_source_cost
desc: |
  A single affine-patch auxiliary pulled back through a nonlinear depth
  prefix has no extra content refund and pays a quartic incoming phase.
tags: []
sources: []
id: L11695
statement: |
  Fix d>=5 and the unit-gap grammar d_i=d+i+floor(sqrt(i)).
  At a=s^2 put e=d_a. For m>=n>=1 and L=m+n+1<=2s, let
  q=2/3, z=2^(e+2)/3^(e+1), Q(Z)=sum_(j=0)^n
  (-1)^j q^(mj) [n choose j]_q Z^j, and let P(Z) be the
  degree-at-most-m truncation of Q(Z)sum_(k>=0)q^(k(k-1)/2)Z^k.
  Set H=(m(m-1)+n(n+1))/2+(e+1)m, and divide
  (3^(H+e)Q(z),3^H P(z)) by its full gcd to obtain (A_l,B_l).
  Using the complete prefix identity 3^P_a u_0+C_a=2^K_a u_a,
  put A'=3^P_a A_l and B'=A_l C_a+2^K_a B_l.
  Then gcd(A',B')=1. For every positive odd source realizing the
  complete prefix through a+L, v2(A'u_0+B')=K_a+E, where
  E=m(m+1)/2+mn+(e+2)L. With Gamma_a=(log2 3)P_a-K_a,
  the original precision minus log2 max(abs(A'),abs(B')) is at
  most E-Gamma_a. Uniformly in the allowed m,n this upper bound
  tends to minus infinity as s tends to infinity.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11695_affine_patch_source_cost

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11695_affine_patch_source_cost/_proof|_proof]]: Exact Gaussian cancellation, ternary denominator endpoints, and a
primitive pullback show that one affine patch cannot pay its prefix.

***

The [proof](_proof.md) is author-recorded, tier 0. Its finite identity
and denominator calculation are included; no external irrationality
premise is needed. The
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/evidence/_index|exact evidence]]
checks four complete prefixes and both residuals before and after
primitive division.

This excludes a specified family of individual auxiliary forms as a
source-escape construction. Combinations of forms from different patches
and adaptive forms for the whole nonlinear series are outside the claim.
It proves neither rationality of that series nor existence of an
infinite integer orbit.

For exactly affine depths the useful cancellation is already covered by
[[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|L3432]]
and the related
[[theory/g1_tower/L3482_unsigned_theta_value/_index|unsigned theta calculation]].
The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/nonlinear_forms|nonlinear tests]]
explain the distinction between this obstruction and the known affine
exclusion.

## Roadmap

The stated single affine-patch pullback obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Constructing multi-patch combinations or adaptive auxiliary forms for the nonlinear series in [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/nonlinear_forms|the nonlinear-forms analysis]] remains open.
