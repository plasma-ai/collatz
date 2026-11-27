---
name: theory/models_computation/burst_compression/L9945_primitive_point_defect_family
title: "A bounded-height defect-one family with expensive constant relations"
desc: "Actual ramp-kernel rows remain primitive but lose rank at 8/9; a cheap polynomial operation repairs a constant relation of height 9^L."
tags: []
sources: []
id: L9945
statement: |
  For every integer L>=1 there is p_L in Z[Y] of degree L, coefficient infinity height at most 32, and p_L(8/9)=9^(-L). Put v0=(1,-1-Y,1,0,0), v1=(0,Y^2,-Y(1+Y),1,0), and v2=(0,0,Y^4,-Y^2(1+Y),1). In the order-two pure-ramp kernel T_(i,k)=Y^((i-k)(i-k-1)/2), i=1,2 and k=0,...,4, the rows R0=v0, R1=p_L v0+(9Y-8)v1, R2=v2 are independent over Q(Y), have coefficient height at most 81, and each has polynomial gcd one. Their nonzero maximal minors have common multiplicity exactly one at 9Y-8. Their raw specializations have rank two and primitive integer constant relation (1,-9^L,0), up to sign. The integral polynomial operation (R1-p_L R0)/(9Y-8)=v1 restores rank three and coefficient height one. Thus defect order and coefficient height alone do not bound the required raw constant relation independently of degree; no lower bound for the original homogenized lattice is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T13:46:37Z
---

# A bounded-height defect-one family with expensive constant relations

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9945_primitive_point_defect_family/_proof|_proof]]: A rational value of denominator 9^L has bounded polynomial coefficients; its kernel embedding separates constant and polynomial operations.

***

The [proof](_proof.md) gives a balanced rational-base construction and
embeds it in actual polynomial kernel equations. This is a precise limit
on constant-row elimination, with a successful polynomial repair.

**Current verification record.** Author-recorded proof, tier 0. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/_index|shared exact evidence reconstructs the examples and their repairs]].

## Roadmap

The family and its stated obstruction are proved at author standing.
Uniform polynomial repair with a paid individual degree remains open in the
[[theory/models_computation/burst_compression/L9947_paid_polynomial_span_supplier/_index|evaluated-span supplier]].
