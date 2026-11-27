---
name: theory/models_computation/L9542_record_power_cut
desc: "Exact first-record renewal, power-cut contraction and the uniform passage-time condition required by positive cut weights."
tags: []
sources: []
id: L9542
statement: |
  Fix 0<beta<1, s>1, t>0 and 0<theta<1. For the positive shortcut 3x+1
  map, let P(y) contain every first-record
  parent r of y with its actual time ell, and let B_theta(y) be the first
  ancestors at most M=floor(y^theta). Then the strict-record
  kernel satisfies K(y)=y^(-s)+sum_P beta^ell K(r), and cutting gives
  K(y)=A_y+sum_B beta^ell K(r), with A_y<=M^(1-s)/(s-1).
  Boundary sources are distinct and ceil((2M+1)/3)<=r<=M. Uniform eventual
  contraction sum_B beta^ell(y/r)^t<=rho, for fixed 0<rho<1, implies
  K(y)=O(y^(-t)) when
  theta(s-1)>=t. This contraction implies ell>=(t/b)log2(y/r)+log2(1/rho)/b
  on each boundary edge, where b=log2(1/beta). Conversely a uniform bound
  ell>=C'log2(y/r), C'>C>0, implies such contraction for some b/t<1/C.
  In the useful range t>b/(log2(3)-1), contraction is impossible for
  theta>=1/log2(3).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:32:03Z
updated: 2026-10-28T05:32:03Z
---

# theory/models_computation/L9542_record_power_cut

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9542_record_power_cut/_proof|_proof]]: A bijective record decomposition, its power-cut supersolution criterion and sharp odd-spine obstruction to large cut exponents.

[[theory/models_computation/L9542_record_power_cut/evidence/_index|evidence/]]: Exact rational renewal and cut tests, native record counterfamilies and source-budget controls.

***

Author-recorded theorem, tier 0. The [proof](_proof.md) includes the exact
definitions, the max-plus depth identity and the quantifiers in the converse.
The [evidence](evidence/_index.md) checks finite native record trees and cut
weights. These computations do not establish eventual contraction.

## Roadmap

The conditional theorem is complete at author standing. Its contraction
premise remains an open route to the kernel estimate in
[[theory/models_computation/L9539_discounted_record_kernel_bridge/_index|L9539]].
For a depth bound with coefficient $C$, the ratio must satisfy $b/t<1/C$.
Positive cut weights therefore require a uniform slow-passage theorem on
the original endpoint's actual record tree. The result does not assert
equivalence with fixed-start FAST or with boundedness, or strict weakness
relative to either.

The open consumer is the
[[research/record_depth_duality/characteristic_hard_factors/_index|characteristic hard-factor sketch]].
