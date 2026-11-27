---
name: theory/models_computation/burst_compression/L4460_distinguished_subsum_budget/positive_cone
title: "Positive-cone elimination"
desc: "An alternative induction for the nonnegative-coefficient specialization."
tags: []
sources: []
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T16:43:58Z
---

# Positive-cone elimination

***

Let S be a fixed finite set of rational primes, and let T be a subset of S.
For positive
integers x_0,...,x_(d-1), let core_S(x)=x/prod_(q in S) q^v_q(x).
Fix rational a_i>=0 with a_0>0, put L(x)=sum a_i x_i, and define

```text
P_a(x) = (prod_i core_S(x_i)) prod_(p in T) |L(x)|_p / |x_0|_p.
```

For every delta>0 there are only finitely many positive integer vectors with
P_a(x)<=||x||_infinity^(-delta). Consequently P_a(x)>=c H^(-delta)
for a positive constant c depending on d,S,T,a,delta. Neither the theorem nor
its constant is uniform in d.

Proof by induction on d, using exactly the finite-place rational Subspace
Theorem on the source card. The forms are the coordinates at infinity and at
q in S outside T, and L,X_1,...,X_(d-1) at every p in T. They are independent since
a_0>0; their product is P_a.

For d=1, P_a=core_S(x_0) prod_(p in T)|a_0|_p is bounded below by a positive
constant, so the assertion is immediate. T empty also follows directly from
prod core_S(x_i)>=1.
For d>1 the solutions lie in finitely many rational hyperplanes c.x=0.
Discard hyperplanes containing no positive vector. On each remaining plane
some c_i are positive and some are negative.

If a_j=0 and c_j!=0, eliminate x_j. Here j!=0; all a_i remain nonnegative
and the coefficient a_0 remains strictly positive.

Otherwise c_i=0 at every index with a_i=0. If c_0>=0, choose j minimizing
c_j/a_j among a_j>0. The minimum is negative. If c_0<0, choose j maximizing
c_j/a_j; the maximum is positive. In either case j!=0, c_j!=0, and

```text
a'_i = a_i - a_j c_i/c_j  (i != j)
```

are nonnegative, with a'_0>0. This follows by comparing each ratio c_i/a_i
with the selected extremum; zero a_i also have zero c_i in this case.

On the hyperplane, L(x)=sum_(i!=j) a'_i x_i. Delete coordinate j. At all
places we have deleted its coordinate form and retained the same L at p,
so exactly (the same L is retained at every p in T)

```text
P_(a')(x without j) = P_a(x)/core_S(x_j) <= P_a(x).
```

If y is the remaining positive integer vector, ||y||<=||x||, so a solution
of the original small-product inequality satisfies P_(a')(y)<=||y||^(-delta).
The induction hypothesis makes the set of such y finite. Because c_j!=0,
each y reconstructs at most one x on this hyperplane. Finitely many planes
give finitely many x. This proves the assertion.


This is an alternative proof of the nonnegative-coefficient specialization
of [[theory/models_computation/burst_compression/L4460_distinguished_subsum_budget/_index|L4460]]. The imported Subspace Theorem and integrality
requirements are the same; the cone argument is not used for mixed signs.
