---
name: theory/g1_tower/L3481_complement_phase_precision/_proof
title: Superadditive support and primitive phase content
desc: |
  An exact min-plus identity on nondecreasing gaps and a uniform bound
  for the primitive statistic of a shared complementary-phase auxiliary.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# Superadditive support and primitive phase content

## The min-plus order

Nondecreasing gaps give S_(i+j)>=S_i+S_j. For one of the partitions
in sigma_D(m), write j_0=E_n0 and j_i=E_(ni-1) for i>=1. Then

    n_0 < S_j0,       n_i <= S_ji  (i>=1),
    m < sum_i S_ji <= S_(sum_i ji).

The conventions also cover n_i=0, when j_i=0 for i>=1. By the definition
of E, the last strict inequality gives E_m<=sum_i j_i. The one-part
partition gives equality. Thus sigma_D(m)=E_m for every D>=1.

## Complementary supports

For the two stated Thue-Morse ramps, direct summation of the increments gives

    S'_n-S_n = 0                         if n=0,1 mod 4,
             = (-1)^tau(k)               if n=4k+2 or 4k+3.

To check this for every k, use
tau(4k+i)=(tau(k),1-tau(k),1-tau(k),tau(k)) for i=0,1,2,3.
The weighted sum of a complete four-term block is zero; the two incomplete
weighted sums are both (-1)^tau(k). In particular S'_j<=S_j+1.

Fix m>=0. A term of U of exponent n>m comes from an index j with
n<=S_j+1. Hence S_j>=m and j>=E_m-1. Its coefficient 2^j is divisible
by 2^(E_m-1).

A term of V of exponent n>m has coefficient 2^(i+j) and exponent

    n=S_i+S'_j <= S_i+S_j+1 <= S_(i+j)+1.

The same argument gives i+j>=E_m-1. Thus every coefficient of both U and V
above degree m is divisible by 2^(E_m-1). Sums or cancellations cannot weaken
this divisibility.

## The shared denominator

Set m=M-L, R_U=AU-B_U and R_V=AV-B_V. Their coefficients through M
vanish. For n>M and 0<=i<=L, n-i>m, so the preceding coefficient bound gives

    [R_U]_n, [R_V]_n in 2^(E_m-1) Z.

Both series converge at q=2/3 in Z_2. Since A(2/3)=0,

    B_U(2/3)=-R_U(2/3),       B_V(2/3)=-R_V(2/3).

Each right side is divisible by 2^(M+E_m)=2^(T-1). Clearing the degree
denominator multiplies by the odd integer 3^L, so the same divisibility holds
for a and b.

For a nonzero pair put g=v2(G). Then g>=T-1 and

    2^T*G_odd/(|a|+|b|)
      =2^(T-g)/(|a|/G+|b|/G) <= 2.

No integer orbit, equality of real and 2-adic values, or occurrence of an
automatic block in an arbitrary H1 tape is used. The result concerns this
specific shared-denominator construction and this specified precision bound.
