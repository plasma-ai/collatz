---
name: theory/models_computation/annular_gluing/L9328_cofinal_balanced_comparisons/_proof
title: "Cofinal balanced windows and their conditional price"
desc: "Exact argument, dependency roles, controls and limits of the stated result."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# Cofinal balanced windows and their conditional price

***

## Nonrationality and unavoidable balance

The recurrence gives in the 2-adics
y_0=-(P-Q)F(Q/P)/P: after N steps the remainder
(Q/P)^N y_N tends to zero because y_N is integral. The real binary
series also converges at u=Q/P<1, with 0<=F(u)<=P/(P-Q).
If F were rational, its reduced rational presentation could have no
pole at u: the bounded coefficients give a real power series analytic
on |X|<1. Evaluation in the real and 2-adic fields would give the
same rational value. Thus -1<=y_0<=0, a contradiction.

[[theory/models_computation/annular_gluing/L9318_comparison_module_dichotomy/_index|L9318 gives a reduced basis with degrees r_0<=r_1, r_0+r_1=N]],
distinct leading positions, and predictable degree. The smaller degree
is unbounded for a nonrational series. Otherwise the nested rational
vector spaces of comparisons of some fixed bounded degree have positive
dimension and stabilize; a common nonzero member makes F=A/B rational.
B cannot vanish in that member, since X^N divides A for arbitrarily
large N.

When r_0<r_1, a minimal vector is unique up to a scalar. If its next
discrepancy is zero it survives unchanged. If not, the new minimal vector
is X times it: the other updated row retains degree r_1. The discrepancy
of the shifted vector at the next step is the same nonzero coefficient.
It therefore continues rising by one until the degrees meet. Since
r_0 is unbounded, such equalities occur arbitrarily late, necessarily
at even N. The basis determinant is cX^N, c nonzero, so evaluation
at u gives rank two at every degree d>=N/2.

## Lattice price at a balanced window

Let M be the displayed binary r by n convolution matrix. Predictable
degree gives rational kernel dimension 2(d-N/2+1)=k, so M has full
row rank r. Its integral kernel Lambda is saturated. Its covolume
Delta is the covolume of the primitive row lattice: the exterior
product of the rows, divided by the common divisor of its maximal
minors, is the primitive orthogonal exterior product. Cauchy--Binet
and Hadamard give Delta<=sqrt(det(MM^t))<=n^(r/2).

In an orthonormal coordinate system of span Lambda, a cube of volume
greater than Delta contains two points equal modulo Lambda: partition
into translates of a fundamental domain and integrate their multiplicities.
Their difference gives a nonzero lattice vector of length at most
2 sqrt(k)Delta^(1/k). Thus lambda_1 has that upper bound. Choose
k independent rows of length at most lambda_k. They span the rational
kernel, whose evaluated image has rank two, so some evaluated pair
is independent. Each row has l1 norm at most sqrt(n)lambda_k and

```text
T <= P^(d+1)sqrt(n)lambda_k
  <= 2 kappa P^(d+1)sqrt(kn)n^(r/(2k)).
```

The general divisibility and strict price argument in
[[theory/models_computation/annular_gluing/L9326_native_comparison_sign_certificates/_index|L9326]]
then proves the asserted source bound: an evaluated independent pair
cannot have both PyU+(P-Q)V dividends zero.

## Weaker sufficient supplier and its open input

A row with U(PU+RV)>0 has D=PyU+RV of the same sign as U for
all y>=1. A row with U=0,V!=0 also has nonzero dividend. These are
source-floor sign guards; L9326 gives other sufficient guards.
An evaluated pair with U_1V_2-U_2V_1!=0 cannot have both dividends
zero. Unbounded source prices in either case contradict the fixed
finite y_0 by the same inequality. No prescribed growth rate is needed.

For each of (243,128),(9,8),(2187,2048), log2 Q-(3/4)log2 P>0
(equivalently Q^4>P^3). A hypothetical infinite source therefore
forces log2 kappa at balanced windows to be at least this positive
linear rate times N, minus O(log N)-log2(y_0+1). A cofinal
subexponential shape bound would suffice, but is unproved. The
existence of two rational directions alone does not price two integer
directions. Neither this supplier nor native exclusion is identified
as strictly weaker than Collatz termination.

## Common-root removal does not finish selection

If A(u)=B(u)=0, primitive Gauss division gives integral quotients by
g=PX-Q. Since g is a unit modulo X^N over Q[X], the quotient pair
stays in the same comparison module. For C=sum_(j=0)^l c_jX^j,

```text
||gC||_2^2 = (P-Q)^2||C||_2^2
 + PQ[c_0^2+c_l^2+sum_(j=1)^l(c_j-c_(j-1))^2] > ||C||_2^2.
```

So a shortest nonzero integral denominator cannot have both evaluations
zero. This removes a common exact root only; it does not remove an
aligned nonzero evaluation or make a second direction affordable.
Positive integrality, the 2-adic limit, and u<1 are essential; the
negative-source and native-five cycle controls do not satisfy them.
