---
name: theory/models_computation/L12533_source_row_mismatch_transport/_proof
desc: "Actual rotation and maximal-block row transport can move an exact zero to a strict nonzero residual."
tags: []
sources: []
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:40:00Z
---

# theory/models_computation/L12533_source_row_mismatch_transport/_proof

***

## Original source and rotation rows

Indices are cyclic. Let E_i denote the literal coordinate vector for x_i.
All rotations satisfy 2^{e_i}x_{i+1}=3x_i+1 over the same original D.
Consequently R_i has image one. If sum c_i=0, V has image zero;
each R_i has odd coefficient sum, so V has even coefficient sum.
The triangle inequality gives the stated mass bound and support bound.
A shift is a coordinate permutation, so it preserves those costs.

Shifting R_i one position gives

    2^{e_i}x_{i+2}-3x_{i+1}
      =1+(2^{e_i}-2^{e_{i+1}})x_{i+2}=1+H_i.

The constant disappears after summation against c. This proves the
rotation identity, including all zero collisions: there is no assertion
that a nonzero combination of rows has nonzero shifted image.

If the coordinates in a balanced form share the same following L
exponents, of total weight E, then the same affine source map acts on
each coordinate. Its additive constant cancels, and the transported
image is 3^L/2^E times the original image. This restricted statement
does preserve zeros. It supplies no identity across unequal contexts.

For the displayed counterexample, the original numerators are

    rho=(227,347,527,797,601), D=13.

Direct multiplication gives v.rho=0, sum v=0, and
(Sv).rho=-2 for Sv=(-15,11,1,-14,17). Its mass is 58, height 17,
and support five. The row coefficients c=(-1,-1,4,-3,1) reconstruct
v exactly. Every rotation is above 17, and 4A<7K. This is a rational
source counterexample to unrestricted zero preservation, not an ordinary
positive integer cycle.

## Actual maximal-block rows

A maximal block starts at s, contains k_s-1 exponent-one edges and
ends with exponent ell_s+1>1. Write t=s+k_s for its next block start
and q_s=(x_s+1)/2^{k_s}. Iterating x -> (3x+1)/2 inside that block
gives

    3^{k_s}q_s-2^{ell_s}x_t=1.

Thus B_s=3^{k_s}E_{q_s}-2^{ell_s}E_{x_t} is another odd-sum unit
row. A zero-sum combination of these rows is an even-sum zero of mass
at most sum |c_s|(3^{k_s}+2^{ell_s}), support at most 2 supp(c).
Under the next-block permutation q_s -> q_t, x_t -> x_u, where u is
the block following t, its image is the same combination of charges

    G_s=(3^{k_s}-3^{k_t})q_t
          -(2^{ell_s}-2^{ell_t})x_u.

This follows by subtracting B_t's unit identity. The permutation
preserves cost. For the native px+c controls the exact unit equation is
p^{k_s}q_s-(p-2)2^{ell_s}x_t=c, with
q_s=((p-2)x_s+c)/2^{k_s}; the same subtraction gives the native
charge formula. Thus this algebra alone distinguishes neither sign nor
multiplier sufficiently to force a strict residual.

## Balanced one-block limitation

For w=(1^{K-1},e), write T=sum v_i and assume v.x=0. All but the
last transition have denominator two. Separating the last edge gives

    (Sv).x = T/2+(1-2^{e-1})v_{K-1}x_0.

When T=0 this is the stated formula. D>0 and K>=2 imply e>=3,
since 2^{K+1}<3^K for K>=2. If x_0>1, a nonzero right side has
magnitude at least 3x_0>3. A one-block next-block permutation is the
identity, so its block mismatch is zero as well. Even coefficient sum
only requires T even; its T/2 term must not be discarded. Growing
unbalanced even-sum rows are therefore a legitimate repair outside
this balanced obstruction.

## Verification and integrality boundary

The argument is direct algebra on one complete source. The retained
replay checks eight weighted/block endpoint witnesses and literal costs;
the short counterexample above is exposed integer arithmetic. On an
ordinary source all literal coordinates, including native quotients,
are odd positive integers. Every even-sum literal image is then even.
A strict nonzero image below two would contradict this, but the row
identities do not force such an image. Standing is author-recorded,
with no independent examination or formal proof.
