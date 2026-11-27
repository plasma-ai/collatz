---
name: theory/models_computation/growing_burst_arithmetic/L8177_two_place_hankel_nonvanishing/_proof
title: "Proof of L8177"
desc: "Author proof with all source, content and height qualifications."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T19:52:10Z
---

# Proof of L8177

***

## Removing the constant root from a recurrence

Suppose P(E)w=0 eventually for a nonzero rational polynomial P and the
shift E. Factor P(T)=(T-1)^sR(T), where R(1) is nonzero. Every fixed
finite rational combination of shifts of w tends to zero in Q_2.
If (E-1)z=0 eventually for such a combination, z is eventually constant;
its two-adic limit forces that constant to be zero. Remove the s factors
successively to obtain R(E)w=0 eventually. Taking real limits gives
R(1)lim w=0, a contradiction. Constant polynomials are covered as well.

## Leading minors and eventual recurrence

Fix b and put f_i=w_{b+i}. Suppose only finitely many positive leading
Hankel determinants are nonzero. If r is the largest nonzero order, solve

\[
f_{i+r}=\sum_{j<r}c_jf_{i+j},\qquad 0\le i<r.
\]

The coefficient matrix is the nonsingular leading matrix of order r.
Put e_i=f_{i+r}-sum_{j<r}c_jf_{i+j}. If e_l is the first nonzero
residual, l>=r. In the leading matrix of order l+1, replace every column
C_j, j>=r, by C_j-sum_{k<r}c_k C_{j-r+k}, using the original columns
on the right. This simultaneous operation is unit triangular. The upper
right r by (l+1-r) block is zero, because its residual indices are below
l. The lower right block has zeros before its antidiagonal and e_l on the
antidiagonal. The new determinant is

\[
\pm\det(f_{i+j})_{i,j<r}\,e_l^{\,l-r+1}\ne0,
\]

contradicting maximality. Therefore every residual vanishes and f satisfies
a recurrence, which the first section excludes. If all positive leading
minors were zero, the first nonzero f_l would instead give a nonsingular
antidiagonal matrix of order l+1. Such an f_l exists because the real
limit is nonzero. This covers that case too.

This elementary implication also occurs in
[[theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_proof|the recurrence step of L4404]].
It is proved here directly; none of that claim's Hardy-space hypotheses is
an input.

## The positive ternary orbit supplies both limits

Use the exact identities of
[[theory/models_computation/growing_burst_arithmetic/L8176_affine_hankel_source_rows/_index|L8176]].
One has v_2(W_t)=a_t>=2t, so W_t tends to zero at two.
Its positive carry increments make it increasing in the real place.
Moreover

\[
W_t=V\,2^{\kappa_t},\qquad
\kappa_t=\sum_{j<t}\log_2\left(1+
 \frac{2^{e_j}-1}{3^{k_j}v_j}\right).
\tag{1}
\]

A divergent integer orbit has no repeated literal state. Apply
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's reciprocal bound]]
to its distinct literal prefixes. In the shifted coordinate n+1, an odd
shortcut step multiplies by 3/2; an even step contributes the factor
1+1/(n+1), whose base-two logarithm is at most 1/(n ln 2).
Thus kappa_t is bounded by K/ln 2, where K is L6000's explicit constant.
It follows that W_t tends to a finite real L>=V>0. This uses L6000 at
its author standing, with its no-repeat hypothesis intact.

For the bounded class e_t=1 and k_t in {2,3}, no reciprocal theorem is
needed. Its normalized increments satisfy

\[
u_j=\frac{2^{a_j}}{3^{K_{j+1}}}
=\frac{1}{3^{k_0}}\prod_{i=1}^{j}\frac{2^{1+k_i}}{3^{k_i}}
\le\frac{1}{9}\left(\frac89\right)^j.
\]

Their sum is at most one. Hence V<=W_t<=V+1 and the same two-limit
argument applies on any hypothetical infinite native source in that class.

## Scope, integrality and controls

The abstract two-place statement concerns a single rational sequence. Its
orbit application uses one positive integer original, exact native valuations,
and distinct positive literal states for L6000. This supplies infinitely many
nonzero orders, not a height estimate, bounded waiting time, or an assertion
that every order is nonzero.

For the positive 3x-1 cycles through 5 and 17, the corresponding normalized
sequence has real limit zero. For the positive 5x+1 cycles through 13 and 17,
the corresponding real sequence grows instead of converging to a finite
nonzero limit. Both miss a hypothesis. The generic matrix identities can
still hold on them, and their source-zero affine rows cannot be used in
L8176's nonzero integer inequality.
