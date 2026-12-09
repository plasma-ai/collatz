---
name: theory/g1_tower/L3466_released_quotient_capture
desc: Explicit coefficient lifts bound the fully released quotient determinant uniformly, but its shortest actual image row is eventually captured at every fixed integer bank.
tags: []
sources: []
id: L3466
statement: |
  Let Phi=sum c_j X^j have nonnegative integer coefficients and some c_j>0
  with j>=1. Fix a,b>0 and use the full coefficient quotient Euclidean
  metric H_D at degrees at most D and contact L=D+1, with weights
  2^j 3^(D-j) times a on P and b on Q. For any fixed j>=1 with c_j>0,
  delta=c_j(2/3)^j and C1=a c_0+b, every D>=j satisfies
  sqrt(det H_D)<=C1(a+C1/delta). If gamma is the minimum nonconstant
  coefficient valuation and iota_D=odd(gcd(c_1,...,c_D)), the fully
  released margin 2^(D+1+gamma+2T)/(iota_D sqrt(det H_D)), for fixed
  T, divided by D+1 tends to infinity. If Phi_2(2/3)=f<0 is one fixed
  integer, every shortest nonzero row of the actual integral image is
  eventually on A=fB. Thus this large margin does not supply root escape.
status: proved
tier: 0
depends_on: [L3460, L3461]
created: 2026-10-27T20:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3466_released_quotient_capture

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3466_released_quotient_capture/_proof|_proof]]: Two explicit released lifts bound the area, while an integer bank ray stays bounded and every off-bank row grows exponentially.

[[theory/g1_tower/L3466_released_quotient_capture/evidence/_index|evidence/]]: Exact coefficient lifts, source normalization, full-content controls, threshold identities, rational one-norm certificates and formal primitive-renewal tests.

***

**Standing.** Author-recorded proof, tier 0. The determinant and capture
statements are proved in [_proof.md](_proof.md). The finite checks in
`evidence/main.py` use the actual coefficient metric, not a product of
unweighted image minima.

[[theory/g1_tower/L3460_complete_release_image_index/_index|L3460 gives the exact released image and precision]].
[[theory/g1_tower/L3461_projective_source_quotient/_index|L3461 defines the quotient metric and the full coefficient consumer]].
The bound is specific to $L=D+1$ with fixed original weights. It supplies
no bound at a prescribed larger aspect ratio, no moving-cut estimate,
and no cofinal primitive family for L527.

## Roadmap

The stated released-quotient determinant bound and eventual row capture at $L = D + 1$ are closed at author standing (tier 0; no independent review or Lean formalization). Establishing larger-aspect-ratio, moving-cut, or cofinal primitive bounds for [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] remains open.
