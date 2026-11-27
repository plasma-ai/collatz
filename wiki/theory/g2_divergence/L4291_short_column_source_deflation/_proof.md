---
name: theory/g2_divergence/L4291_short_column_source_deflation/_proof
title: "Proof of short column deflation"
desc: "Primitive polynomial division and a bounded integer divisible by q^m prove deflation; an isolated-bit family shows why height must be charged."
tags: []
sources: []
created: 2026-10-26T10:10:39Z
updated: 2026-10-26T10:10:39Z
---

# Proof of short column deflation

This is an author-recorded proof. The primitive polynomial qX-p divides
gamma over Q[X], hence over Z[X] by Gauss's lemma. Write its quotient as
eta and extend coefficient lists by zero. The reverse triangle inequality
in the coefficient l1 norm gives

~~~text
H=||qX eta-p eta||_1 >= (p-q)||eta||_1=R||eta||_1.
~~~

Put w_j=sum_i eta_i epsilon_(j+i), defined for 0<=j<=m. The constant
columns give q w_(j+1)=p w_j+t for 0<=j<m. Thus

~~~text
q^m(Rw_m+t)=p^m(Rw_0+t).
~~~

Coprimality implies q^m divides Rw_0+t, whereas
|Rw_0+t|<=R||eta||_1+|t|<=2H<q^m. It must be zero. The recurrence
makes every w_j equal to the integer -t/R, proving one division.

The new window is m+1 and the norm is at most H/R. Because R>=1, the
strict height hypothesis continues to hold. The degree drops by one,
so iteration ends precisely when no qX-p factor remains, preserving
degree plus window length.

## Why the height hypothesis is present

For any m>=1 let

~~~text
gamma=(qX)^(m+1)-p^(m+1),
eta=sum_(i=0)^m p^(m-i)q^i X^i,
epsilon=0^m 1 0^m.
~~~

Then gamma=(qX-p)eta. All m gamma-columns are zero: its two nonzero
coefficient positions miss the central one. The m+1 eta-columns are
q^m,pq^(m-1),...,p^m and are not constant. The coefficient norm
p^(m+1)+q^(m+1) is too large for the height hypothesis.

## Complete arithmetic image in the paired ternary recurrence

For qv_(j+1)=pv_j-9+epsilon_j with p=243,q=128,R=115, put

~~~text
N_gamma=R sum_i gamma_i v_i+t-9 sum_i gamma_i.
~~~

Integer endpoints and constant columns imply q^m divides N_gamma:
its successive translates satisfy qN_(j+1)=pN_j. Writing
q^i v_i=p^i v_0+C_i gives the entire original image

~~~text
A=R sum_i gamma_i p^i q^(d-i),
B=R sum_i gamma_i C_i q^(d-i)+(t-9 sum_i gamma_i)q^d,
q^(d+m) divides A v_0+B.
~~~

The deposit formula gives |C_i|<=9(p^i-q^i)/R. Therefore
|A|<=RHp^d and |B|<=9Hp^d+10Hq^d, yielding
|A|+|B|<=134Hp^d. Each division improves this upper bound by at least
Rp while preserving d+m. Any preceding prefix must still be composed
and charged; this statement does not reset the source.

When gamma=(qX-p)eta satisfies the shortness hypothesis, its old
certificate is identically zero: N_gamma=Rw_0+t=0. Deflation constructs
a different image; it is not normalization of that zero image. The
final coefficient A is nonzero, but A v_0+B may still vanish.
[[theory/g2_divergence/L4292_short_relation_nonzero_evaluation/_index|L4292 gives the explicit positive integer failure of that additional inference]].
