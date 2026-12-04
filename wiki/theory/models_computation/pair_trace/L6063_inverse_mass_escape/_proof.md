---
name: theory/models_computation/pair_trace/L6063_inverse_mass_escape/_proof
desc: "Proof and exact scope of L6063."
tags: []
sources: []
created: 2026-10-28T03:50:00Z
updated: 2026-10-28T03:50:00Z
---

# theory/models_computation/pair_trace/L6063_inverse_mass_escape/_proof

***

## Pointwise decay of the inverse operator

For nonnegative functions on the positive integers define

    Kf(x)=f(2x)/4+(9/4)1_(x=2 mod3) f((2x-1)/3), f_h=K^h 1.

Its terms are exactly the positive predecessors under the shortcut map.
Induction shows that f_h(x) sums W^2 over all actual length-h incoming
heads, where W=3^P/2^h. Each source m occurs at most once at a fixed h.
The affine formula with nonnegative carry gives Wm<=x, so its summand
is at most x^2/m^2.

For fixed m, a nonperiodic endpoint x is met at most once. If x is
periodic, repeated visits multiply W by the period clock A. The cycle
has at least one odd step and positive carry, so x=A x+B with B>0,
hence A<1. The corresponding summands again tend to zero. Dominated
convergence over m, with summable bound x^2/m^2, proves

    f_h(x)->0 for every fixed positive integer x.                 (1)

No conjecture or absence of divergent orbits is used in (1).

## Completion mass on a full joining class

Suppose a divergent orbit has finite completion L(n)=lim x_h/A_h>0.
Let D be its positive joining class. All its members are nonperiodic
and have finite positive completion labels, with L(m)>=m. For an edge
T(m)=x, the tail-clock identity gives

    L(2x)=2L(x), L((2x-1)/3)=(2/3)L(x).

Thus nu(x)=L(x)^(-2) is a finite measure on D. Reindexing positive
predecessors, all of which lie in the same joining class, gives

    sum_D nu(x) Kf(x)=sum_D nu(x) f(x)                           (2)

for every nonnegative f. Infinite sums are legitimate by nonnegativity.
In particular sum nu f_h=sum nu for every h.

There is no contradiction between (1) and (2). The same fixed original
head from n to x_h contributes

    f_h(x_h)>=A_h^2,
    nu(x_h)=1/[A_h^2 L(n)^2],
    nu(x_h) f_h(x_h)>=1/L(n)^2.                                 (3)

A nonperiodic positive integer orbit leaves every finite set; finite
completion then gives A_h->infinity. The atoms in (3) escape to infinity
at unbounded function values. Hence {f_h} is not uniformly integrable
with respect to nu. Finite total mass alone cannot interchange the
pointwise limit and the sum. A uniform-integrability input here would
exclude the hypothesized orbit, but is not supplied by (1) or (2).

## A finite-root control and its tail

Let D_7 be the positive sources eventually reaching 7. Label 7 by 8,
and label m by 8/W for its unique head into 7. The endpoint is not
periodic, as its explicit orbit is
7,11,17,26,13,20,10,5,8,4,2,1,2. Along every positive head
the quantity (x+1)/A is nondecreasing, since an odd step preserves it
and an even step increases it by 1/A. Thus L(m)>=m+1.

Every source in D_7 except its root maps to another member. Reindexing
therefore gives the boundary identity

    sum_(D_7) nu(x)(K1(x)-1)=-nu(7)=-1/64.                      (4)

As |K1-1|<=3/2 and nu(m)<=1/(m+1)^2, truncating at m<=B has
absolute residual at most 3/(2B). Complete forward resolution through
B=10000 verifies the control. Each nonhit closes in 1,2; exhausted
limits fail. Independent complete predecessor layers at x=5,7,23
and 0<=h<=7 agree with K^h1, using m<=2^h x from inverse positivity.

## Scope and signed controls

The fixed-source summability and positive-cycle contraction are genuine
uses of the positive 3x+1 affine carry. On 3x-1 the cycle 5,7,10 has
clock 9/8, so the period-clock argument fails. For 5x+1 the analogous
operator has coefficient 25/4 and the inverse guard is modulo 5.
Its positive cycles contract, so pointwise decay alone is again no
convergence theorem. The signed next-order discrepancy and all-start
JOIN remain open. This mass argument does not change the original
annular weights or supply their signed transport estimate.
