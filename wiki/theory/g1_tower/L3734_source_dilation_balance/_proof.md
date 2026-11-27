---
name: theory/g1_tower/L3734_source_dilation_balance/_proof
title: Proof of the complete source dilation balance
desc: Termwise source cancellation, differentiation along the full coupled segment and exact outer normalization prove the balance and its geometric-trial lower bound.
tags: []
sources: []
created: 2026-10-28T02:16:32Z
updated: 2026-10-28T02:16:32Z
---

# Proof of the complete source dilation balance

Write x_t=T_(a,c)^t(n), and use the notation on the owning card.
Every state and coefficient belongs to this one positive integer source.

## The coupled identity

At internal time t+1, the coefficient of R is
u^(2x_(t+1))-u^(ax_t+c). At an odd state it vanishes. At an even
state it is u^x_t-u^(ax_t+c); the two exponents are distinct since
(a-1)x_t+c is nonzero for positive even x_t. Time zero and time N
give the two monomials B. Different internal times are orthogonal,
as are both endpoints and all the internal rows. Therefore

    R=B+J, ||R||^2=2+2e_N, <G,H>=N-1-e_N.                (1)

For comparison, literal parity projections E_N and O_N also give

    F_N(s,u^2)=u^(2n)+s[E_N(s,u)+u^c O_N(s,u^a)]
                                      -s^N u^(2x_N).     (2)

Removing the parity selectors would remove the source law. A tautological
time shift alone does not imply (2).

## The full signed weight

The marginal logarithmic masses of G and H both equal
M_N=integral log(1+|F_N|^2). Differentiate along Z_theta=H+theta R:

    d/dtheta log(1+|Z_theta|^2)
       =2 Re R conjugate(Z_theta)/(1+|Z_theta|^2).

The segment and both circles are compact, so differentiation and integration
commute. The integrated endpoint difference is zero, proving Lambda(R)=0.
Linearity over the reals and (1) give Lambda(J)=-Lambda(B). Since
2|z|/(1+|z|^2)<=1, each unit endpoint monomial contributes at most one
in absolute value. Hence |Lambda(J)|<=2.

The identity retains all heat scales as well. For t>0 set

    K_t(U)=-2t Re integral integral_0^1
                  U conjugate(Z_theta) exp(-t|Z_theta|^2) dtheta.

The two heat marginals agree, so K_t(R)=0 and K_t(J)=-K_t(B).
Maximizing 2t r exp(-t r^2) over r>=0 yields

    |K_t(B)|<=2 sqrt(2t/e),
    Lambda(U)=-integral_0^infinity exp(-t) K_t(U) dt/t.    (3)

For the endpoints, the displayed bound is integrable against exp(-t)/t
at zero and infinity. For general fixed finite U the same bound with its
finite L1 norm justifies the identity. This is not a sign assertion for
individual heat scales.

## The complete phase payment across spatial scales

Set W=1+|H|^2, C=R conjugate(H), A=W+|R|^2, and

    D=(A+sqrt(A^2-4|C|^2))/2, r=C/D,
    Q_sc=integral log(D/W), S_sc=-2 integral log|1+r|.

The discriminant is positive and D>|C|. The quadratic with roots D
and A-D has value -|R|^2 at W, so W<=D<=W+|R|^2. Also
1+|H+R|^2=D|1+r|^2. Equal marginal masses imply Q_sc-S_sc=0.
Jensen and W>=1 now give

    0<=Q_sc=S_sc<=integral log(1+|R|^2/W)
                 <=log(1+||R||^2)=log(3+2e_N).           (4)

The residual R in (4) is a dilation difference, not a later time block.
Nothing here compares this positive scale payment with a return payment.

## The normalized geometric trial

Let W_d=1+|F_N(s,u^d)|^2. For each u, this strictly positive Laurent
polynomial in s has reciprocal-conjugate paired zeros and no unit-circle
zeros. Choosing the outside zeros gives the polynomial outer factor A_d,
uniquely normalized by A_d(0,u)>0 and |A_d|^2=W_d. The equivalent
formula obtained by exponentiating the analytic projection of log(W_d)/2
shows measurable dependence on u and

    2 log A_d(0,u)=integral_s log W_d,
    ||A_d(.,u)||_2^2=N+1.                                (5)

The zero-free ratio A_a/A_2 has an analytic square root with positive
time-zero value. Boundary bounds for the factors give a time-Hardy
function h=(A_a/A_2)^(1/2). Spatial Haar invariance in (5) yields
integral log|h(0,u)|=0. Its complete energy against F_N(s,u^2) is

    E_mid=integral sqrt(W_2 W_a)
         =N+1-(1/2)||sqrt(W_2)-sqrt(W_a)||_2^2.           (6)

The real-valued map z -> sqrt(1+|z|^2) is 1-Lipschitz. Since |H|
equals |F_N(s,u^a)|, the squared difference in (6) is at most ||R||^2.
This proves N-e_N<=E_mid<=N+1.

Every infinite positive integer orbit has infinitely many odd steps:
otherwise it would halve a fixed positive integer indefinitely. Thus
N-e_N=1+#{t<N-1:x_t odd} tends to infinity. This proves only the
failure of this specific geometric trial, including on periodic sources.
At the signed fixed point n=1,a=3,c=-1, all W_d are equal and its energy
is exactly N+1. Signed linear combinations of ratios are not covered.
