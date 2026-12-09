---
name: theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_proof
title: "L12950: Entropy visit bounds with the terminal correction"
desc: "Entropy visit bounds with the terminal correction."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# L12950: Entropy visit bounds with the terminal correction

***

Let H(a)=-a log_2 a-(1-a)log_2(1-a), and fix
1/2<alpha<log_3 2. Put theta=H(alpha)>0 and rho=alpha log_2 3<1.
For a distinct positive shortcut segment x_0,...,x_L define
N(k)=#{i<=L:x_i<=2^k}.

Two elementary facts include their finite boundary. First, a k-step
parity word determines exactly one residue modulo 2^k, by inductively
solving the branch equation; odd multipliers are invertible modulo powers
of two. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Thus distinct positive n<=2^k have distinct length-k words.
Second, if such a word has a odd steps, then T^k(n)<2*3^a: its initial
term is at most 3^a, and its additive term is a sub-sum of
sum_(r=0)^(k-1)3^a 2^(r-k)<3^a.

For indices i<=L-k with x_i<=2^k, the class with more than alpha k
odd steps has size at most

    sum_(a>alpha k) binom(k,a) <= 2^(H(alpha)k).

Indeed for t=alpha/(1-alpha)>1 the sum is at most
t^(-alpha k)(1+t)^k. The remaining indices inject under i->i+k into
distinct orbit states below 2*3^(alpha k), and the last k indices cost
at most k. Hence, including L<k,

    N(k) <= N(floor(rho k)+2)+2^(theta k)+k.

For all sufficiently large k the first index is less than k and
2^(theta*(floor(rho k)+2-k))<=1/2. Choose C to cover smaller k, and
large enough that 2^(theta k)+k<=C*2^(theta k)/2 thereafter. Strong
induction proves N(k)<=C*2^(theta k), uniformly in the segment and L.
Taking alpha approaching log_3 2 from below, and rounding log_2 X up,
gives a bound C_theta X^theta for every theta>H(log_3 2).

For the explicit choice alpha=17/27, exact integer inequalities

    3^17 < 2^27,
    27^567 <= 2^540 * 10^210 * 17^357

certify rho<1 and H(alpha)<=20/21. Thus exponent 20/21 is admissible.
The finite tail checks are controls; the Chernoff proof covers all k.

## Original-source excursion consequence

On a positive coefficient survivor, L6000 bounds the reciprocal sum.
The exact multiplicative identity x_u/lambda_u=
m product_(j<u,x_j odd)(1+1/(3x_j)) therefore gives a finite source
constant B_m bounding x_u/lambda_u and a finite positive Gamma limit.
The coefficient-stopping bridge gives distinct states. Let
Lambda_H=max_(4n<=H)lambda_(4n). Every lambda_u with u<=H is at most
(27/8)Lambda_H, by its at most three remaining shortcut steps. The visit
count applied to all H+1 states yields

    H+1 <= C_theta ((27/8) B_m Lambda_H)^theta.

For Pi_m(H)=max_(4n<=H)log(lambda_(4n)/(4n+1)), this gives

    Pi_m(H)>=(1/theta-1)log(H+1)-c_(m,theta).

In particular 1/20 is admissible. Taking all theta above H(log_3 2)
gives liminf Pi_m(H)/log H >= kappa_0, where
kappa_0=1/H(log_3 2)-1. A source with finite stopping time has a fixed
finite live set and bounded Pi_m(H). Consequently the all-source strict
upper liminf bound by kappa_0, or by any fixed 0<kappa<=kappa_0, is
equivalent to L529 at the inherited coefficient-stopping bridge.
This is a lower estimate on a survivor, not the missing upper supplier.
Geometrically increasing orbits have only logarithmically many visits
below a height, so this count alone does not exclude them.
