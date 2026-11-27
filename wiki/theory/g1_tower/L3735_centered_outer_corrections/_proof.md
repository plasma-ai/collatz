---
name: theory/g1_tower/L3735_centered_outer_corrections/_proof
title: Proof of normalized centered outer corrections
desc: Canonical polynomial factors, full orthogonal projection and an explicit spatial normalization give the exact energy and its scope.
tags: []
sources: []
created: 2026-10-28T02:16:32Z
updated: 2026-10-28T02:16:32Z
---

# Proof of normalized centered outer corrections

All circle measures are normalized. The finite integer exponents may
repeat. Time orthogonality always gives ||F_N(.,u)||_2^2=N.

## Canonical factors and zero-time directions

For a positive integer d, W_d=1+|F_N(s,u^d)|^2 is a strictly positive
Laurent polynomial in s. Pairing its zeros by reciprocal conjugation and
choosing the zeros outside the disk gives the polynomial factor A_d of
degree at most N-1, with |A_d|^2=W_d and A_d(0,u)>0. It is unique.
The analytic-projection expression for its logarithm gives measurable
coefficient dependence on u, and

    ||A_d(.,u)||_2^2=N+1,
    2 log A_d(0,u)=m_d(u):=integral_s log W_d.             (1)

Its inverse is analytic in time and bounded by one on the circle.

Set A_j=A_(d_j), r_j=A_j(0,u)/A_0(0,u), and D_j=A_j-r_j A_0.
Every D_j and T_p=s^p A_0 has time-zero coefficient zero. For any
coefficients depending measurably on u, put

    h=1-sum_j alpha_j(A_j/A_0-r_j)-sum_p gamma_p s^p,
    P_h=A_0-sum_j alpha_j D_j-sum_p gamma_p T_p.

Then h(0,u)=1 and the entire weighted norm is

    integral_s |h|^2(1+|F_N(s,u^(d_0))|^2)=||P_h||_2^2. (2)

The degree of T_p is at most N-1+p. Formula (2) uses all these rows,
including those beyond the old graph cut.

## Projection and exact normalization

Let v_i enumerate all D_j and T_p, Gamma_(ij)=<v_i,v_j> and
b_i=<v_i,A_0>, with inner product conjugate-linear in the first slot.
Finite-dimensional orthogonal projection gives

    e(u)=||A_0-proj_V A_0||_2^2=N+1-b*Gamma^dagger b.      (3)

A measurable singular-value decomposition supplies the projection even
where the rank changes. Its coefficients need not be bounded separately.
The projected numerator has squared norm at most N+1, its time-zero
coefficient is A_0(0,u), and division by A_0 is a contraction into
time-Hardy space. Consequently the quotient is well-defined almost
everywhere, has finite integrated complete energy, and satisfies

    h_0=1, exp(m_(d_0)(u))<=e(u)<=N+1.                   (4)

There is no lost normalization at small singular values: the assertions
concern the projected numerator and its quotient, not individual
coordinates in an ill-conditioned basis. If desired, fixed-N time and
spatial trigonometric approximations approximate the quotient in both
unweighted and graph-product norms while keeping its time-zero row one.
The spatial approximations can be Laurent.

Now L=integral_u log e is finite, since 1<=e<=N+1. With
w(u)=exp(L/2)/sqrt(e(u)), one has

    integral log w=0,
    integral log|(wh)_0|=0,
    integral |wh|^2(1+|F_N(s,u^(d_0))|^2)=exp L.          (5)

Integrating the logarithm of (4) and using spatial Haar invariance proves
M_N<=L<=log(N+1). In particular the original mass M_N, not a mass of
an unrelated source, is bounded by this construction. If d_0 changes
with N, (5) is used only to bound M_N; it is not a claim that d_0(N)x_t
is one fixed orbit for a rationality consumer.

## Increasing the correction space

At K+1, the first K+1 scales are twice their old values. Canonical
normalization gives A_(2d)(s,u)=A_d(s,u^2). Pulling an old correction
back by u -> u^2 and setting the extra coefficient to zero gives

    e_(N,K+1,P)(u)<=e_(N,K,P)(u^2),
    L_(N,K+1,P)<=L_(N,K,P).                              (6)

Enlarging P decreases e pointwise. These are fixed-cut assertions;
they imply no monotonicity as the graph cut N changes.

If P increases through all positive time shifts, Taylor polynomials of
A_0(0,u)/A_0(s,u) give h_0=1 and converge at each u in the complete
norm. Thus e decreases to A_0(0,u)^2. The bound (4) and dominated
convergence give L decreasing to M_N. This approximation theorem is
general to finite graphs and supplies no bound as N tends to infinity.

## Exact controls

For N=2 and distinct x_0,x_1, put delta=x_1-x_0 and
lambda=(3+sqrt(5))/2, beta=1/lambda. Then

    A_d=sqrt(lambda)(1+beta s u^(d delta)).               (7)

With two distinct scales, D_1 spans the nonconstant coefficient for all
u outside a finite set. Its correction is
h=1/(1+beta s u^(d_0 delta)), with e=lambda. The exceptional set has
Haar measure zero. This saving is not specific to the ternary map.

At the positive signed fixed point x_t=1, F_N=u sum_(t<N)s^t.
Every W_d, hence every A_d, is identical. The bare dilation space is
zero for every K, and e=N+1. This exact control failure is repaired
by the time directions, not by a claim of generic matrix rank.

For a pure period-p source and N>=p, the lag-p autocorrelation is
N-p at every spatial u. Thus ||T_p||^2=N+1 and
<T_p,A_0>=N-p. The one-direction optimum is

    N+1-(N-p)^2/(N+1)
        =2(p+1)-(p+1)^2/(N+1).                          (8)

Adjoining other directions can only lower it. Choosing gamma_p=1 gives
the literal multiplier 1-s^p with complete energy 2+2p, including
its final p product rows. This admits the ternary period-two source 1,
the signed period-one source 1 and period-three source 5, and the
quinary period-seven source 13. For a periodic tail after K_0, the
same literal multiplier has energy at most 2+2K_0+2p.

All these formulas retain both multiplier and graph-product norms.
They supply neither a ternary-specific closing gain nor a cofinal bound
under the all-level H1 hypothesis.
