---
name: theory/models_computation/L11212_quadratic_newton_pivots/_proof
title: "Proof: Exact Newton pivots for the complete quadratic source"
desc: "Every free Cramer direction has an exact source valuation, giving a sufficient odd-count nonvanishing test after full specialization."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Proof: Exact Newton pivots for the complete quadratic source

***

Use exactly L11178's complete two-component source:

```text
q0=2^10/3^8, r=2/3, z0=2^38/3^27, z1=(32/27)z0,
c0=-51/5, c1=(56/5)(32/27)^5,
h_k=r^E_k(c0*z0^k+c1*z1^k), f_k=q0^C(k)h_k,
H_j=sum_(k<j)f_k, S=sum_(k>=0)f_k in Q_2,
mu_j=q0^(-C(j)-Jj)lambda_j, U=sum mu_j,
V=sum mu_j H_(J+j), Lambda=SU-V.
```

The second component of h_k has relative binary valuation 28+5k,
so v2(h_k)=38k+E_k without cancellation. The infinite sum converges
because its valuations grow quadratically. For a kernel vector,

```text
Lambda=sum_(t>=n) q0^C(J+t) R_t,
R_t=sum_j q0^(tj)h_(J+t+j)lambda_j.
```

This follows by expanding each complete tail S-H_(J+j), reindexing it
by k=J+t+j, and using the n canceled rows. No head or source component
is removed.

For rows t1<t2 and columns a<b, an increasing assignment has cross-term
cost 10(t2-t1)(b-a) more than the reversing assignment. Its E contribution
can improve by at most 2(b-a), since a binary cumulative count is
1-Lipschitz. Removing an inversion therefore strictly reduces the total
valuation. Every square minor with increasing rows and columns has a
unique least-valuation reversing product, hence is nonzero.

Cramer's rule for e^(m)_i replaces pivot column i by m. Subtracting the
two reversing-product valuations gives exactly

```text
10*C(n-i)+38(m-i)+E_(J+m)-E_(J+n-1)
 +(n-1-i)*epsilon_(J+n).
```

All summands are nonnegative, and the 38(m-i) term is positive. This
also proves the stated 2-integrality, for every binary tape.

The residual R_n is the quotient of the minor with rows 0,...,n and
columns 0,...,n-1,m by the left n-minor. In its reversing product,
changing m changes only the row-zero assignment. For m=n the numerator
has all h arguments J+n, whereas the denominator has all arguments
J+n-1. Its valuation, including q0^C(J+n), is nu. Changing m adds
38(m-n)+E_(J+m)-E_(J+n).

For t>n the residual's valuation increases from that at n by
38(t-n)+E_(J+t)-E_(J+n). The external tail factor increases it further
by 10[C(J+t)-C(J+n)]. Thus the first residual uniquely minimizes the
whole convergent tail. This proves the exact infinite-value identity,
including its nonvanishing.

The free coordinates give lambda=sum_(m=n..d)lambda_m e^(m).
After dividing by 2^(nu+phi), the terms of minimal valuation are odd
2-adic units and the other terms are even. An odd number of odd units
has odd sum. This proves the lower bound and its sufficient equality
criterion; an even number may still have a nonzero higher-valued sum.

For the polynomial specialization from L11207,

```text
X_m=2^(38d)*6561^D*z0^(-m)P_m(q0),
v2(X_m)+kappa_m
 =38(d-n)+v2(P_m(q0))+E_(J+m)-E_(J+n).
```

The common summand does not change the minimum set. Since q0 is even,
an odd P_n(0) makes P_n(q0) odd. If epsilon_(J+n+1)=1, every later
E_(J+m) exceeds E_(J+n), while every P_m(q0) is 2-integral. The minimum
is then uniquely n. This proves an implication only; existence and
height of such polynomial tuples remain separate questions.
