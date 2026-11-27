---
name: theory/g1_tower/L3829_fixed_residual_envelope
desc: "Finite modular-inverse cells exactly maximize the denominator bound for a fixed primitive residual."
tags: []
sources: []
id: L3829
statement: |
  Let N,S be nonnegative integers and k a positive integer prime to six.
  Over all positive coprime integers x,y with |x-y|=k define
  E_k(N,S)=max 2^min(v2(x),N)3^min(v3(y),S)/(y*k).
  For each u in {0,...,N}, z in {0,...,S}, epsilon in {-1,1}, let
  t(u,z,epsilon) be the least positive integer such that gcd(t,k)=1,
  t=-epsilon*k*3^(-z) modulo 2^u, and 3^z*t+epsilon*k>0.
  The maximum exists and is exactly
  max_(u,z,epsilon) 2^u/(k*t(u,z,epsilon)).
  Each least t can be found by at most k successive members of its
  arithmetic progression starting at its first positive allowed member.
  If E_k=A/B in lowest terms, then A is a power of two and k divides B.
  Every maximizing primitive pair is among
  y=3^z*(B/k), x=y+epsilon*k, 0<=z<=S, epsilon in {-1,1},
  with positivity, coprimality and the exact displayed factor checked.
  There is no numerator or coefficient-height cutoff. This maximum
  concerns the denominator lower-price bound only, not a minimum of
  the complete rational-center price. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:57:39Z
---

# theory/g1_tower/L3829_fixed_residual_envelope

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3829_fixed_residual_envelope/_proof|_proof]]: Least positive representatives of capped valuation cells prove the exact residual envelope.

***

The [proof](_proof.md) is author-recorded, tier 0. The result reduces an
infinite set of primitive pairs to finitely many exact cells. It does not
select residuals or align rational centers on a fixed integer orbit.

[[theory/g1_tower/L3828_primitive_center_renewal/_index|The primitive-core price bound]] explains the quantity being
maximized. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/controls|The actual-word controls]] apply the formula to
k=1,5,527 and then pay both center heights. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/evidence/_index|The evidence]]
recomputes all cells and checks independent small exhaustive cases.

## Roadmap

The finite reduction is proved at author standing. Its asymptotic growth
for varying clocks and residuals, and the separate actual-word upper-price
construction, remain open in the linked research sketch.
