---
name: theory/g1_tower/L3585_uniform_rank_phase_height/_proof
desc: Fixed-dimensional offset bounds give uniform bank-height control and a geometric tail for the soft sum.
tags: []
sources: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:40:00Z
---

# theory/g1_tower/L3585_uniform_rank_phase_height/_proof

***

The [[theory/g1_tower/L3580_priced_resonance_resource/_index|two-coordinate
inequality B10]] is the sole arithmetic input. It is a specialization of
the published Evertse theorem, not a numerical or growing-dimensional
estimate. All logarithms below have base two.

## Uniform dependence on the bank height


Fix a nonnegative integer threshold s and rank weights
1=w_1>=w_2>=...>=0 tending to zero. Let E_w be the weighted sum of
(ell-s)_+ over decreasing one-run lengths ell. For every eta>0 there
are constants C_eta,D_eta>=0, independent of the positive odd integer M
and integer a>=0, such that

    E_w(3^a M-1) <= eta*a+C_eta*log2 M+D_eta.          (1)

The uniformity is already present in Evertse's fixed two-coordinate
inequality B10 in L3580. For a one-run occupying bits l through K-1,
its canonical positive odd offset c has log2 c<l and
v2(3^a M+c)=K. In fact c<3^a M. B10 therefore gives, with H=log2 M,

    ell=K-l <= (1+epsilon)H+epsilon*alpha*a+C_epsilon,
    alpha=log2 3.                                    (2)

The outside factors of M and c have been bounded by M and c, not
omitted. The source constant depends on epsilon and the fixed dimension,
not on M. All coordinates are positive, so nondegeneracy is automatic.

For S_R=sum_(r<=R)w_r and q_R=w_(R+1), the remaining run lengths
sum to at most H+alpha*a+1. Hence

    E_w <= [S_R(1+epsilon)+q_R]H
           +alpha*(S_R*epsilon+q_R)*a
           +S_R*C_epsilon+q_R.

Choose R with alpha*q_R<eta/2, then epsilon with
alpha*S_R*epsilon<eta/2. This proves (1), with fixed R and fixed
two-coordinate arithmetic throughout. No uniformity in a growing
S-unit dimension is used.

For geometric weights w_r=2^(1-r), one may instead sum (2) with
total weight two. Taking epsilon=kappa/(4alpha) gives

    E_w(3^a M-1)-kappa*a
      <= 2(1+epsilon)H+2C_epsilon-(kappa/2)a.        (3)

This is a theoretical uniform tail bound with an ineffective constant.
It is not a numerically usable cutoff for a finite scan.

## Maximizers and separately priced records are logarithmically localized

Fix kappa>0, and write

    Psi(M)=max_(a>=0)[E_w(3^a M-1)-kappa*a].

Apply (1) with eta=kappa/2, and abbreviate its constants by C,D.
Since the exponent-zero candidate is nonnegative,

    0 <= Psi(M) <= C*H+D,
    every maximizing a satisfies a <= 2(C*H+D)/kappa. (4)

The same proof localizes every separately profitable run satisfying
ell-s-kappa*a>0: its phase is O(H+1), uniformly in M. Each such
phase has O(H+1) bits and runs. Therefore the number of these records
is O((H+1)^2), their mass sum(ell-s-kappa*a)_+ is O((H+1)^3), and
their position-weighted mass sum(l+1)(ell-s-kappa*a)_+ is
O((H+1)^4). The constants are ineffective but fixed. These are upper
bounds; they supply no transport or lower-capacity theorem.


## Soft sum


For a fixed theta>0 define the soft resource

    Z_theta(M)=sum_(a>=0) 2^(theta*(E_w(3^a M-1)-kappa*a)),
    U_theta(M)=log2 Z_theta(M)/theta.

It is finite by (1). More precisely, use the constants C,D in (4),
enlarging D to be positive. Put
A=ceil(2*(C*H+D-Psi(M))/kappa)>=0. The first A+1 terms are at most
2^(theta*Psi), and the rest have a geometric majorant of ratio
2^(-theta*kappa/2). Thus

    0 <= U_theta(M)-Psi(M) <= O(log(H+2)).            (8)


The constants depend only on the fixed weights, s, kappa, and theta.
No effective exponent cutoff follows from the stated ineffective bounds.
The static argument also works with multiplier five and a changed fixed
prime set; it supplies no orbit exclusion for that map.
