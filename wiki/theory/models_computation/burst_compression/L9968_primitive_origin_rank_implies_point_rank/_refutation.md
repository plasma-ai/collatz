---
name: theory/models_computation/burst_compression/L9968_primitive_origin_rank_implies_point_rank/_refutation
title: "Paid primitive origin rank guarantees original pair rank two: refutation"
desc: "Exact argument, controls, and scope of the stated proposition."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# Paid primitive origin rank guarantees original pair rank two: refutation

***

This assertion is false, even for the same all-zero infinite word at
every order. [[theory/models_computation/burst_compression/L9962_paid_constant_and_edge_ghosts/_index|L9962 supplies the integral Gaussian kernel rows]]
$B_0,\ldots,B_n$ of degree at most $n^2$ and coordinate coefficient sums
at most $2^n$. Their free-constant matrix in the origin chart is
$(-1)^nI$. Also $(B_0)_0=1$ and $(B_i)_0=0$ for $i>0$.
Put $L=9Y-8$ and set

$$R_0=B_0,\qquad R_i=YB_0+LB_i\quad(1\le i\le n).$$

These are exact integral kernel rows. The first coordinate of $R_i$ is
$Y$; another coordinate has a nonzero constant from $-8B_i(0)$.
Thus their polynomial component gcd is one, and the coefficient of $Y$
in the first component makes their integer content one as well. Their
change determinant over $\mathbb Q(Y)$ is $L^n\ne0$. Their free
constant matrix is diagonal with nonzero entries. Yet
$R_i(q)=qB_0(q)$ for every $i>0$, so the separately homogenized original
pairs have rank one. They are nonzero pairs: writing $t=q^{8n}z$, one has
$t<2^{-n}$ because $3^{16}>2^{25}$ and $3^5>2^7$. The nonconstant
part of $Q_{B_0}(z)$ has absolute value at most
$t(2^n-1)<1$, since the Gaussian coefficients at $q$ are bounded by
their values at one. Its constant term is one. No displayed evaluated
row or original pair is zero.

The degree is at most $n^2+1$ and each coordinate coefficient sum is at
most $18\cdot2^n$. Consequently, with $\lambda=\log_2 3$, every
complete surplus is at least

$$
(120-70\lambda)n^2+(74-46\lambda)n
 +7-2\lambda-\log_2(90),
$$

which tends to infinity. All the claimed input qualifications hold.

In this family the origin determinant has order zero and its constant
matrix is diagonal. Canonical origin cofactors only multiply each row
by a nonzero integer. Removing its integer content returns the same
primitive row up to sign. There is no common polynomial factor to
remove. This is a fixed point of the proposed iterative repair, not
just a first unsuccessful pass.

There is nevertheless an exact, cheap polynomial repair:

$$\frac{R_i-YR_0}{9Y-8}=B_i.$$

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/evidence/_index|the exact executable witnesses]] checks the fixed point and this division at $n=3,4,6$.
The counterexample refutes the asserted guarantee for a supplied family,
not the existence of another paid family. It isolates the need to bound
polynomial pivot combinations exposing the original point's factors.
[[theory/models_computation/burst_compression/L9963_point_and_degree_polynomial_recovery/_index|Degree-preserving rational point recovery leaves that integral-height obligation open]].
The simpler family $B_0+(9Y-8)B_i$ is also tested: origin recovery does
expose individually divisible rows there, which is why the factor $Y$
in the displayed masked family matters.
