---
name: theory/models_computation/L9263_binary_primitive_minor_height
title: "A binary primitive minor height bound"
desc: "The all-prefix bound 4^r for the primitive shortened-kernel relation fails on an exact rank-127 binary example."
tags: []
sources: []
id: L9263
statement: "For every r>=1 and every binary word eps_0,...,eps_(2r-2), if M=(eps_(i+j)-eps_i)_(1<=j<r,0<=i<r) has rank r-1, then a primitive integer vector spanning ker_Q M has coefficient l1 norm at most 4^r."
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T22:15:00Z
updated: 2026-10-28T22:24:28Z
---

# A binary primitive minor height bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9263_binary_primitive_minor_height/_refutation|_refutation]]: A retained binary matrix has one primitive kernel direction whose norm exceeds 4^128.

***

## Statement

For every r>=1 and every binary word eps_0,...,eps_(2r-2), if
M=(eps_(i+j)-eps_i)_(1<=j<r,0<=i<r) has rank r-1, then a primitive integer vector
spanning ker_Q M has coefficient l1 norm at most 4^r.

**Standing.** Refuted at author scope, tier 0, by the r=128 witness in the
[refutation](_refutation.md). No independent review is asserted.

The primitive generator has norm greater than 4^128 and the complete
maximal-minor gcd is one. Its exact rank and primitivity make this a lower
certificate for every nonzero integer vector in the one-dimensional
kernel, without interpreting a lattice search failure as a lower bound.

The [[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/_index|normal-index supplier analysis]]
uses the example to delimit a possible extension of triangular bounds.
It does not refute a larger base, an eventual subsequence estimate, or
useful selection in wider kernels. The witness is a finite positive
ordinary source; it is not an infinite counterexample to binary-block
exclusion or to Collatz convergence.

## Roadmap

The stated all-prefix bound is refuted. The larger source-dependent
supplier remains open in the linked research.
