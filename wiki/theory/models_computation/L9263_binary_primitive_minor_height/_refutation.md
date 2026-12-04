---
name: theory/models_computation/L9263_binary_primitive_minor_height/_refutation
title: "Exact primitive-height counterexample"
desc: "A retained binary matrix has one primitive kernel direction whose norm exceeds 4^128."
tags: []
sources: []
created: 2026-10-28T22:15:00Z
updated: 2026-10-28T22:15:00Z
---

# Exact primitive-height counterexample

Use r=128 and the first 255 digits of the `binary_random` tape in
`wiki/research/cofactor_approximation/kernel_selection/width_repair/normal_indices/evidence/assets/binary_sources.json`.
The exact primitive vector is retained in the adjacent
`assets/primitive_height_witness.json`. The
[evidence entry point](../../../research/cofactor_approximation/kernel_selection/width_repair/normal_indices/evidence/main.py)
reconstructs the matrix, checks rank 127 and its primitive integer kernel
generator, and verifies the full maximal-minor gcd is one. It checks the
stored vector against this recomputation, rather than trusting the stored
norm or a cached success flag.

The coefficient l1 norm is

~~~text
H=127548810876510090905268715417709648197291550950583873244096715070699558442849
 > 4^128.
~~~

Since the rational kernel has dimension one and this vector is primitive,
every nonzero integer vector in the kernel is an integer multiple of it.
Thus no alternative generator has a smaller norm. This refutes the stated
universal bound.

The same tape has a positive ordinary realization for 260 digits in the
GE_bin coordinates. The evidence reconstructs its fixed original and
checks the source determinant at r=128 is nonzero. This additional
realization is finite, and does not claim an infinite positive trajectory.
The inequality H*243^128<16384^128 is also checked exactly; the example
does not refute the larger sufficient threshold in
[[theory/models_computation/L9262_normal_index_source_certificate/_index|the conditional source certificate theorem]].

The refutation is computational author evidence, tier 0. Its exact input
word and integer vector are retained with the research owner. It has not
received independent whole-statement verification.
