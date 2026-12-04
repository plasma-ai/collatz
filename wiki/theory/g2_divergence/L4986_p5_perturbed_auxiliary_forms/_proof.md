---
name: theory/g2_divergence/L4986_p5_perturbed_auxiliary_forms/_proof
title: 'Proof of the uniform auxiliary-form height bound'
desc: |
  Pigeonholing the exact integer rows gives one small form; minimality prevents a zero pair.
tags: []
sources: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:45:00Z
---

# Proof of the uniform auxiliary-form height bound

***

Let epsilon_j be any sequence in {0,1}, not necessarily automatic, and put

```text
q=8/9, t=1024/2187,
delta_k=sum_(j=1)^(k+1) epsilon_j-epsilon_1,
e_k=k(k-1)/2+delta_k,
F(T)=sum_(k>=0) q^e_k T^k.
```

For the literal depth word `product_(j>=1)(2^(j+epsilon_j)3)`, the complete
inverse affine carry gives `u_0=q^(1+epsilon_1)F(t)/27`. Thus irrationality
of the two-adic F(t), if established, excludes even a rational source for
that whole word. The factor is rational and nonzero; this is not a density
or a multiplicity statement.

Write l=log_2(3). For even n, let ell=n/2 and m=9n. Seek integers X_0,...,X_n such that

```text
Q_X(T)=sum_(j=0)^n X_j q^(mj) T^j,
P_X(T)=[Q_X(T) F(T)]_(degree<=m),
[T^(m+i)] Q_X(T) F(T)=0,       1<=i<=ell.            (P1)
```

After dividing the i-th equation by q^e_(m+i), its coefficients are q^E_ij,
where

```text
E_ij=j(j+1)/2-ij+delta_(m+i-j)-delta_(m+i).
```

Write lo_i=min_j E_ij and hi_i=max_j E_ij. Multiplication by
`2^(-3lo_i) 3^(2hi_i)` clears the row. The resulting integer entries are

```text
A_ij=2^[3(E_ij-lo_i)] 3^[2(hi_i-E_ij)].             (P2)
```

Dividing a row by its integer gcd is permitted. All entries are positive.
Since delta_k-delta_(k-j) lies in [0,j],

```text
hi_i-lo_i <= ((n-i)^2+n+i)/2,       1<=i<=n/2.
```

Indeed the upper envelope is `j(j+1)/2-ij`, whose maximum on 0<=j<=n is
at n in this range of i; the lower envelope `j(j-1)/2-ij` has minimum
`-i(i+1)/2`. Since 8<9,

```text
log_2 max_j A_ij <= 2l(hi_i-lo_i).
```

Here is a direct pigeonhole proof, with no imported Siegel-lemma premise.
Take all integer vectors in [0,H]^(n+1). Their A-images occupy at most
`product_i(H sum_j A_ij+1)` boxes. If

```text
H^(n+1-ell) > product_i(sum_j A_ij+1),              (P3)
```

two vectors have the same image; their difference is a nonzero kernel vector
with |X_j|<=H. The product bound and the displayed row range give

```text
log_2 H <= (7l/12)n^2+O(n log n).                  (P4)
```

The constants are uniform over every binary epsilon sequence. The coefficient
7/12 comes from summing (n-i)^2 for 1<=i<=n/2 and dividing by n/2+1.
This part is a direct proof; lattice reduction is used
only to find finite examples, not as a proof of (P4).

For any such X, the odd integer

```text
D=3^(m^2+n^2+8m+n)                                (P5)
```

clears both P_X(t) and Q_X(t). To check it, a numerator term at degree k<=m
has q-exponent `mj+(k-j)(k-j-1)/2+delta_(k-j)`; its maximum is at most
`[m(m-1)+n(n+1)]/2+m`. The t denominator contributes at most 7m. The Q
denominator is smaller. The real estimates

```text
|Q_X(t)| <= H/(1-t),
|P_X(t)| <= H/(1-t)^2 < 4H
```

follow from q^e_k<=1 and q^(mj)<=1. After (P1), the first possible
remainder degree is k=m+ell+1. Minimizing `mj+(k-j)(k-j-1)/2` gives
`m(m+2ell+1)/2`, at j=ell and ell+1. Every individual summand's valuation
strictly increases at subsequent degrees. Therefore

```text
v_2(D[Q_X(t)F(t)-P_X(t)])
  >= V:=3m(m+2ell+1)/2+10(m+ell+1).                 (P6)
```

The value infinity is allowed in (P6). The real and two-adic sums are never
identified. Combining (P4)--(P6) gives a quadratic valuation/height margin

```text
[135-(991/12)l] n^2-O(n log n) > 0                 (P7)
```

for all sufficiently large n. Positivity is certified without a decimal
comparison by `3^991<2^1620`.

One can also ensure that the evaluated integer pair (DP_X(t),DQ_X(t)) is
not (0,0). Choose a nonzero integer kernel vector of least sup norm. If both
values vanish, X(S) is divisible over Z by aS-b, with

```text
S=q^m t=b/a, a=3^(2m+7), b=2^(3m+10), a>b.
```

Gauss's lemma gives X(S)=(aS-b)Y(S) with Y integral. Dividing P_X and Q_X
by the corresponding linear polynomial in T preserves their formal
vanishing order, so Y is another vector in the same kernel. Comparing
coefficients from the leading end gives
`||Y||_infinity<=||X||_infinity/(a-b)<||X||_infinity`, a contradiction.
This prevents a zero pair; it does not prevent a nonzero pair from taking
exactly the unknown rational value F(t).
