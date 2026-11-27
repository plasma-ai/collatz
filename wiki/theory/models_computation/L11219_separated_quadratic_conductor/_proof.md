---
name: theory/models_computation/L11219_separated_quadratic_conductor/_proof
title: "Proof: Actual-source separated-component conductor"
desc: "Separating both exponential components gives exact nonzero source values, with finite minimum-degree and full-price limitations."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Proof: Actual-source separated-component conductor

***

Write C(k)=k(k-1)/2 and retain

    q=2^10/3^8, r=2/3, z=2^38/3^27, rho=32/27,
    c0=-51/5, c1=(56/5)rho^5, c=2^11/3^7,
    epsilon_k=popcount(k) mod 2, E_k=sum_(i<=k) epsilon_i,
    h_k=r^E_k z^k(c0+c1 rho^k), f_k=q^C(k)h_k,
    H_j=sum_(k<j)f_k, S=sum f_k in Q_2, xi=-(35+cS)/27.

Q is a formal polynomial variable, distinct from q. The numerical dyadic-half base is q^4. With L_j=C(j)+Jj,

    R_t(lambda)=sum_j q^(tj) h_(J+t+j) lambda_j,
    mu_j=q^(-L_j)lambda_j, U=sum mu_j, V=sum mu_j H_(J+j),
    Lambda=SU-V=sum_(t>=n)q^C(J+t)R_t(lambda),
    27U xi+35U+cV=-c Lambda,

when the first n rows vanish. Every head and both original coordinates remain.

A source-exclusion contradiction is conditional on xi=M for one fixed positive ordinary
integer M (or xi=p/s for a fixed rational in the stronger conclusion).
It is not an unconditional construction of an impossible integer at every M.
A nonzero primitive pair with growing K-log2 height contradicts that same
fixed source price. Changing finite congruence lifts supplies no such argument.



To transfer the useful tape-only relation to the actual source, first require
both component sums to vanish separately. For each t<n impose

    sum_j Q^(tj) r^E_(J+t+j) rho^(b*j) P_j(Q)=0, b=0,1.       (P1)

This preserves both actual components and supplies a sufficient, stronger
kernel. It is not equivalent to the coupled n-row kernel. Let i=2t+b. At
Q=q its entries have valuation

    5ij+E_(J+floor(i/2)+j).

The 5ij mixed difference strictly dominates the cumulative binary-count
mixed difference, so every square minor has a unique reversing minimum.
In particular the 2n by 2n left block is nonsingular for every binary tape.
At d=2n the polynomial kernel has rank one over Q(Q).

For its free Cramer direction at m=2n, the first-component residual at t=n
has valuation

    5C(2n)+E_(J+2n)+E_(J+2n-1)-E_(J+n-1).                  (P2)

Derivation: subtract the reversing valuations of the 2n-pivot determinant
and its (2n+1)-row augmentation. The bilinear difference is 5C(2n).
The E terms telescope to the displayed three terms. Replacing the last row
2n by 2n+1 changes neither its assigned column zero nor its E argument,
so the second-component residual has the same valuation. The actual
c1*rho^(J+n) multiplier has 28+5(J+n) extra binary bits; c0 is a unit.
Therefore the first component uniquely dominates their complete sum.
Moving t beyond n changes the E term by E_(J+t)-E_(J+n); the external
q^C(J+t) and z^(J+t) factors then strictly increase valuation.

For a polynomial tuple P in this one-dimensional kernel, use
lambda_j=z^(-j)P_j(q). Its exact nonzero complete value is

    v2(Lambda)=10C(J+n)+38(J+n)+5C(2n)
       +E_(J+2n)+E_(J+2n-1)-E_(J+n-1)+v2(P_(2n)(q)).       (P3)

Thus nonvanishing itself survives the tape. The intended cheap product
relation does not survive unchanged. The exact cofactor tuple, divided by
its full polynomial gcd and coefficient content, is a primitive generator.
Its maximum Q-degree is consequently the minimum possible nonzero tuple
degree at that n,d,J. Exact results are:

| n | d | J | minimal Q-degree | generator coefficient bits | complete K | primitive height bits | margin |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 4 | 3 | 6 | 27 | 667 | 641 | 26 |
| 3 | 6 | 5 | 22 | 63 | 1355 | 1429 | -74 |
| 4 | 8 | 7 | 52 | 107 | 2274 | 2611 | -337 |
| 5 | 10 | 8 | 54 | 85 | 3152 | 3364 | -212 |
| 6 | 12 | 10 | 170 | 229 | 4480 | 5989 | -1509 |
| 8 | 16 | 14 | 392 | 391 | 7824 | 11696 | -3872 |

Every pair uses the complete actual Thue source, both components, its own
least denominator and whole pair gcd. Formula (P3) is checked against three
exact residuals and the actual source modulo K+3 bits. No original is changed.

The proposed degree D=n(n-1) product transfer is false at each displayed
instance: that polynomial module contains no nonzero relation. These finite
minimum degrees do not prove an asymptotic cubic lower bound or exclude a
cofinal exceptional family. The generic cofactor degree ceiling after
removing the common lowest Q power is n(n-1)(2n+5)/3; the n=5 example has
additional polynomial factors and illustrates why it cannot be declared a
universal lower bound. The negative primitive margins refute only the
selected finite witnesses as payers. Norm optimality among higher-degree
multiples and every possible individually refunded image remain unproved.

Post-mortem: separately killing the two components yields a clean exact
conductor, but imposes twice as many rows. Retain (P3) as a source-sensitive
certificate; use coupled equations to seek the missing cheap directions.
The coupled Schur lift L11220 is a separate repair; this subclass does not exhaust the actual source.
