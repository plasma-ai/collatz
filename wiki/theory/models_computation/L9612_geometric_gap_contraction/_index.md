---
name: theory/models_computation/L9612_geometric_gap_contraction
title: "L9612: geometric gap interpolation lowers the complete rational maximum"
desc: "geometric gap interpolation lowers the complete rational maximum."
tags: []
sources: []
id: L9612
statement: "Let m>=3, d!=0 and a_0,...,a_(k-1)>=1 be integer gaps of a positive rational fixed cycle for the affine branches x/2 and (m*x+d)/2. Put p=sum a_i, D=2^p-m^k, and let x_i be the odd-cut labels. For cyclic rotations r_l and positive real weights lambda_l summing to one, suppose b_i=sum_l lambda_l*a_(i+r_l) are integers. Then the target of gaps b has the same (p,k), is positive, and its odd labels satisfy z_i<=product_l x_(i+r_l)^lambda_l. If the positively weighted gap rotations are not all identical, every inequality is strict and the complete maximum is strictly smaller. This holds for both signs of d when the fixed cycle is positive, and does not imply ordinary integrality. If every source gap is in {1,2}, every integral convex mean of its rotations is an original rotation."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:57:34Z
updated: 2026-10-29T05:03:26Z
---

# L9612: geometric gap interpolation lowers the complete rational maximum

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9612_geometric_gap_contraction/_proof|_proof]]: geometric gap interpolation lowers the complete rational maximum.

***

**Standing.** Author-recorded, tier 0. No independent verification or solution of L526 is asserted.

The [argument](_proof.md) states the complete scope and qualifications.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/_index|Source cumulative rounding]] places this result in the source-dependent selection argument, whose ordinary unit forcing step remains open.

## Verification

Read the argument and run the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/evidence/_index|exact local evidence]] from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/evidence/main.py

## Roadmap

The stated conditional or bounded result is closed at author standing. Its application does not discharge the full unit-source selector.
