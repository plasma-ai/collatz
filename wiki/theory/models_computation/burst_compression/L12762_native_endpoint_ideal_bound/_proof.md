---
name: theory/models_computation/burst_compression/L12762_native_endpoint_ideal_bound/_proof
title: "Native and binary parts of the endpoint ideal — proof"
desc: "Complete author-recorded argument at the stated scope."
tags: []
sources: []
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T11:58:25Z
---

# Native and binary parts of the endpoint ideal — proof

***

Use [the statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the full conventions]].


The complete index I(A) is a native unit by L12753. In the deletion of
column zero select the odd columns k=2c+1, 0<=c<n, and reverse the rows
by a=n-i. Their h exponents are

    e_(a,c)=(c-a)^2+C_(H_a)-C_(H_a-2(c-a)-1),  H_a=9n-3a.

The diagonal exponent is epsilon_(H_a-1). The sequence of slopes
Phi(v+1)-Phi(v)=v+epsilon_(M+v) is nondecreasing and increases strictly
over every displacement of two. In a determinant assignment this gives
strict uncrossing whenever two selected odd columns are reversed. Hence
the aligned permutation is the unique assignment of least total h
exponent. Its coefficient is a power of 8, a unit at b. The minor has
native valuation exactly 2 sum_a epsilon_(H_a-1). The full deletion
index divides this minor, proving the native bound on its quotient g_0.

For the binary assertion select columns 2,4,...,2n. Their binary minima
occur in row i at k=2i. To see that this is also a minimum over odd
columns, write k=2(i+d) or 2(i+d)+1. The lower-profile exponent relative
to k=2i is respectively

    d(d+1)+C_(M-i-2d)-C_(M-i),
    (d+1)^2+C_(M-i-2d-1)-C_(M-i).

Binary increments make both expressions nonnegative. Strict uncrossing
with even column displacement two gives the unique minimum determinant
assignment k=2i. Its total binary valuation is zero. This minor is in
both the full matrix and its endpoint deletion, so both indices and
their quotient g_0 are odd. The conclusion controls no nonnative prime
and does not prove the stronger constant native exponent six.
