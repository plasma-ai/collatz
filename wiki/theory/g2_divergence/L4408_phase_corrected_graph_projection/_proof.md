---
name: theory/g2_divergence/L4408_phase_corrected_graph_projection/_proof
title: Outer phases and the graph Schur complement
desc: The adjoint graph source becomes constant after a spatial outer phase, and weighted time prediction gives the positive defect.
tags: []
sources: []
created: 2026-10-26T22:20:00Z
updated: 2026-10-26T22:20:00Z
---

# Outer phases and the graph Schur complement

All measures are normalized. We prove
[[theory/g2_divergence/L4408_phase_corrected_graph_projection/_index|the
phase-corrected projection theorem]]. For the fixed polynomial F,
the weight w is smooth and bounded above and below by positive
constants. Define the time outer function explicitly by

$$
b(s,u)=\exp\left[-\frac12\int_{\mathbb T}
 \frac{z+s}{z-s}\log w(z,u)\,dz\right].
$$

The real part of its exponent is the Poisson extension of
-log(w)/2. Thus |b|^2=1/w on the boundary and b(0,u)=1/W(u)>0.
Both b and its inverse are bounded time-analytic functions at
this fixed polynomial. The same formula in u defines the
spatial outer f with |f|^2=W^(-2) and f(0)=exp(-M/2).
It too is bounded and invertible.

## The graph projection and its phase

Put H=H^2(D^2), Jq=(q,Fq), and A=J^*J=I+M_F^*M_F. Since
A>=I, the range of J is closed. View it inside the square of
H^2(D_s;L^2(T_u)). The ambient vector (b,bF) has norm one:
its pointwise squared norm is w|b|^2=1. For a spatial phase
phi with |phi|=1, its graph projection is J A^(-1)J^*[phi(b,bF)].
The adjoint source is

$$
J^*[\phi(b,bF)]
 =P_{s,u,+}(\phi w b)
 =P_{s,u,+}(\phi/\overline b)
 =P_{u,+}(\phi W).
\tag{1}
$$

The last step uses that 1/bar(b) is anti-analytic in time and
its time-constant coefficient is W. Choose phi=fW. It has
modulus one, and phi W=fW^2=1/bar(f). Spatial Hardy projection
of this anti-analytic inverse gives just its constant:

$$
J^*[fW(b,bF)]=e^{M/2}1,
\qquad h=e^{M/2}A^{-1}1.
\tag{2}
$$

Projection cannot increase norm. Let a=<1,A^(-1)1>>0. The
A-inner-product Cauchy-Schwarz inequality shows that the unique
minimizer with q(0,0)=1 is A^(-1)1/a and its energy is E=1/a.
Therefore

$$
h(0,0)=e^{M/2}/E>0,\qquad
\|Jh\|^2=e^M/E\leq1,\qquad E\geq e^M.
\tag{3}
$$

For comparison the unphased vector has multiplier
A^(-1)P_(u,+)W. If h^0=P_+b, g^0=P_+(bF), C=g^0-Fh^0,
its multiplier is exactly h^0+A^(-1)M_F^*C. Thus projection
pays the complementary error, but that unphased correction
need not preserve any particular old coefficient. Equation (2)
removes this cancellation issue at the origin; its quantitative
lower bound is still an additional problem.

## A positive time-zero defect

Split H as H_0 plus sH, where H_0 is the spatial Hardy space
at time zero. The Schur complement S of A is the positive
operator whose quadratic form is

$$
\langle v,Sv\rangle
 =\inf_{q(0,u)=v(u)}\int w|q|^2,
\qquad P_0A^{-1}P_0=S^{-1}.
\tag{4}
$$

The minimizer exists: the affine subspace is closed and the
bounded quadratic form is at least the usual norm squared.
If spatial analyticity is relaxed, the unique time-only
minimizer for each u is r_v=v b/b(0,u)=vWb. Indeed q/b is
time-analytic with constant vW, so its nonconstant part is
orthogonal to that constant. This also proves for every q
with the prescribed time-zero value that

$$
\int w|q|^2=\int |v|^2W^2+\int w|q-r_v|^2.
\tag{5}
$$

Taking the infimum gives S=T_(W^2)+Delta with precisely the
nonnegative defect in the statement. Nothing in (5) asserts
that the relaxed minimizer is spatially analytic.

## Periodic basins and the retained source

If x_t is periodic for t>=K with period p, take q=1-s^p.
Its origin is one and its norm squared is two. In qF_N, terms
cancel when both indices are in the periodic part. The sum of
absolute coefficients is at most D=2K+2p, even if N<K or N<p;
both unmatched endpoints are counted. Thus

$$
E_N\leq\|q\|^2+\|qF_N\|^2\leq 2+D^2.
$$

Since M_N>=0, (3) gives the asserted origin bound. This applies
separately to any fixed complete positive basin and to allowed
signed cycles; it assumes no unknown orbit is periodic.

For an actual shortcut prefix the identity
(1-sL)F_N=u^n-s^N u^(x_N) holds. Multiplying by the constructed
h_N gives exactly

$$
(1-sL)(h_NF_N)=h_Nu^n-s^Nh_Nu^{x_N}
                         -s[L,M_{h_N}]F_N.
$$

The phase construction changes neither endpoint nor the full
projector constraints of that original integer source.
