---
name: theory/models_computation/L11187_quadratic_vertical_line/_proof
title: "Real tails and an integral vertical coordinate"
desc: "Dyadic valuation removes the remaining binary denominator after ternary clearing; real smallness then forces zero."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Real tails and an integral vertical coordinate

***

Write f_k=q^binom(k,2)h_k and H_m=sum_(k<m)f_k. The real
and dyadic series converge separately; denote their sums by S_inf
and S_2. They are not identified with each other.

The actual source has 0<h_k<32*z1^k. Therefore

```text
T_inf(m)=sum_(k>=m)f_k
 <= 32*z1^m*q^binom(m,2)/(1-z1*q^m)=B_m.           (1)
```

Indeed the term at m+s is bounded by the first displayed numerator
times (z1*q^m)^s*q^binom(s,2), and the last factor is at most one.
The positive constants q,z1 are both less than one, so the geometric
denominator is positive for every m>=0.

Put mu_j=W_j lambda_j. Finite summation and the n cancelled rows give
the absolutely convergent real identity

```text
S_inf U-V
 = sum_(t>=n)sum_(j=0..d)mu_j f_(J+t+j).           (2)
```

If U=0, positivity of the deposits implies

```text
|V| <= (d+1)T_inf(J+n)||mu|| <= (d+1)B_(J+n)||mu||. (3)
```

In Q_2 the same hypothesis gives V=-Lambda, so v2(V)>=nu by
L11178. That claim also gives the ternary denominator bound for the
second original coordinate cV, where c=2^11/3^7. All its denominator
primes are 2 and 3. Thus N=3^D3*cV has no ternary denominator, and
v2(N)>=nu+11>=0 removes its binary denominator as well. Consequently
N is an integer. Membership in Z[1/6] alone would not suffice for
this conclusion; the nonnegative binary valuation is used.

If V is nonzero, N is a nonzero integer, whence

```text
2^(nu+11) <= |N|
 <= 3^D3*(2^11/3^7)*(d+1)B_(J+n)||mu||.
```

Cancelling 2^11 proves the stated inequality. It is an inequality
for the complete coefficient coordinate; no content has been discarded.

For the asymptotic statement put h=8log_2(3), w=h-10. The exact
conductor and denominator yield

```text
nu = 10[binom(J+n,2)+binom(n,2)]+O(J+n+1),
D3*log_2(3)=h*binom(J,2)+O(J+d+1),
log_2 B_(J+n)=-w*binom(J+n,2)+O(J+n+1).
```

The errors are uniform in the tape since 0<=E_k<=k+1. Combining
these expressions gives

```text
nu-(D3-7)log_2(3)-log_2((d+1)B_(J+n))
 = [h(beta+1/2)+5]n^2+O(n+log(n+1)).
```

At the stated proportions this coefficient exceeds the first-minimum
coefficient of L11179. A shortest nonzero vector cannot have U=V=0
by L11183; for sufficiently large n the present bound also rules
out U=0,V nonzero. Hence U is nonzero. No estimate for its relative
real size follows from this argument.
