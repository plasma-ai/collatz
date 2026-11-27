---
name: theory/spine_potential/paid_excursion/L11415_finite_native_cone_existence/_proof
title: "L11415: Proof"
desc: "Every sufficiently wide binary window has a positive conic representation, with explicit dual and Cramer bounds that do not pay the asymptotic price."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11415: Proof

***

If s_0=0, choose C=1,b=0. Otherwise suppose s_0 is outside the
finitely generated cone of M_0,...,M_(K-1). Real separation gives
a vector w with

    w.s_0>0,   w.M_j<=0 for every j.

This rational system has a rational solution. Scale so w.s_0>=1.
Let r be the rank of all its constraint rows. Choose r independent
coordinate columns in this constraint matrix and set the remaining
coordinates of w to zero. Every attainable vector of constraint
values still has a representative in this coordinate subspace.
The restricted feasible polyhedron is nonempty and pointed: its
common lineality is the kernel of a rank-r matrix in r coordinates.
It therefore has a vertex. At that vertex w.s_0=1 is active;
otherwise small scaling in both directions preserves feasibility,
contradicting extremality. Select r-1 other independent active
homogeneous constraints, all rows from M.

Their cofactor null vector is an integral multiple of the vertex,
oriented so its dot product with s_0 is positive. That dot product
is a nonzero integer, hence at least 1. Every coordinate is bounded
by (r-1)!p^(r-1), since each M entry lies in [-q,p]. After restoring
the zero coordinates we obtain an integral separator with

    w.s_0>=1,   ||w||_1<=h(h-1)!p^(h-1)=B_h.

Set f_j=w.s_j. The conic inequalities give
f_(j+1)>=(p/q)f_j. Thus f_K> B_h under the width hypothesis,
while the binary state bound gives f_K<=||w||_1<=B_h, a
contradiction. Hence s_0 lies in the cone. Rational polyhedrality
provides a nonnegative rational representation and clearing gives
the asserted integral one.

For the coefficient bounds, reduce a representation to at most h
independent columns. If there are r nonzero columns, choose r
independent coordinate rows. Invert this r by r integer system by
Cramer's rule, with right side in {0,1}. The determinant has absolute
value at most r!p^r, and a numerator determinant at most r!p^(r-1).
After sign orientation and primitive cancellation the coefficients
remain nonnegative and do not increase. These bounds are at most
the displayed h-dimensional bounds. The zero-target case was handled
separately.

This is finite combinatorial existence, with no assumption of a
positive admitted original. At a positive native original it feeds
[[theory/spine_potential/paid_excursion/L11414_native_positive_conic_certificate/_index|the source-positive consumer]].
Its elementary raw coefficient bound is only

    delta(C+(qx-p)b)<=h!p^h+(p+q)h h!p^(h-1).

Dividing by p^h still leaves a factorial allowance unless primitive
cancellation or stronger structure pays it. This is an insufficient
upper bound, not a lower bound on the best filter. Existence also
holds on the native-five control and does not itself exclude any
infinite binary native orbit.
