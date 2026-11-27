---
name: theory/models_computation/burst_compression/L12108_narrow_original_rectangle_rank/_proof
title: "Pair rank in a narrower original rectangle — argument"
desc: "Exact author argument with the original-pair scope and controls."
tags: []
sources: []
created: 2026-10-29T08:30:00Z
updated: 2026-10-29T08:30:00Z
---

# Pair rank in a narrower original rectangle — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the fixed-word profile conventions]].

Take the
unchanged word, any M>=n+1, and d=n+1 in the original rectangle.
Its n equations have full row rank, so its point kernel has dimension
two. Its original-pair image has rank two if

    (epsilon_(M-1),epsilon_M) != (1,0).

In fact the same conclusion holds for arbitrary central bits when
n+2 is not divisible by three. Only the first, simpler condition is
needed in [[theory/models_computation/burst_compression/L12109_paid_constant_block_original_pairs/_index|the constant-block construction]].

Proof: use [[theory/models_computation/burst_compression/L9978_general_original_rectangle_consumer/_index|the row-space duality and subtraction argument]] with the smaller rectangle. A nonzero
linear relation on the original pairs would produce a nonzero U of
degree at most n for which UF has the n+1 consecutive zero coefficients
at indices M,...,M+n. Full row rank itself follows from the zero-block
argument with degree n-1. The zero block in UF is beyond its first
nonzero coefficient. A lower Newton face crossing it has length at
least n+2; the product-face bound gives at most n+2. Equality is forced.
Its endpoints are M-1 and M+n+1, the U face has endpoints 0,n, and
the F face has endpoints M-1,M+1. The latter is possible only at a
10 transition in the two specified central bits. This proves the first
condition, including the case where Q alone was the putative relation.

For the additional condition, this exceptional F face has slope 3M.
After normalization its initial polynomial over F_2 is 1+X+X^2: the
three original coefficients have odd units after their exact powers of
two are removed. The initial polynomial of UF, with its first monomial
removed, is 1+X^(n+2), because all intermediate coefficients are zero.
Thus 1+X+X^2 must divide 1+X^(n+2) in F_2[X]. Its roots have order
three, forcing 3|(n+2). This establishes the stated additional case.
No conclusion is asserted in the remaining exceptional cases.

The executable check enumerates every local word of length 2n at n=1,...,6.
The modular original-pair ranks are certified lower bounds here because
the original constraint matrix already has rank n modulo the same prime.
All claimed cases have rank two. At n=1 the central word 10 has rank one,
so omitting all exceptional qualifications would already be false.
At n=2,...,6 the tested exceptional words also have rank two, but this
extra finite observation is not used as a theorem.
