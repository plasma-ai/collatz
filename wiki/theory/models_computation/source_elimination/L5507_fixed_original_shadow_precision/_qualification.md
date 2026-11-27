---
name: theory/models_computation/source_elimination/L5507_fixed_original_shadow_precision/_qualification
desc: "Full ternary lift debt, the maximal seventeen-cycle rate deficit and an exact denominator cost."
tags: []
sources: []
created: 2026-10-27T20:30:00Z
updated: 2026-10-27T20:30:00Z
---

# theory/models_computation/source_elimination/L5507_fixed_original_shadow_precision/_qualification

***

## Pulling a residual compiler back to the original label

Suppose a native prefix V of length a and o odd letters takes an
original rational center alpha-B to eta=n/3^q, with n prime to3 and
original denominator exponent q0=q+o. Replacing eta by N/3^q shifts
the pulled-back original offset by

    B_new-B=2^a*(n-N)/3^(q+o).

Thus B_new is integral if and only if N=n modulo3^q0. Congruence
only modulo3^q loses the o consumed ternary digits. This is an exact
affine identity, not a heuristic based on the number of residue classes.

Take alpha=13103*2^64/3^53 and B=25. The native prefix
(OOOEOOOEEEO)^5 has length55 and35 odd letters, and leaves
eta=-9678803489/3^18. The explicit136-letter residual word retained
in the evidence has18 odd letters, ends at -1 and numerator

    N=-90985143395574897372115278506323361106371.

It gives d=(n-N)/3^18=234848558553068413921999046638738, with
v3(d)=0. Its original pullback has denominator3^35, namely

    B_new=8461311046304776161554193188969418943301009985059
           /50031545098999707.

It therefore fails to define a positive integer companion. If more
generally |n|<3^q0/2 and N!=n, full compatibility forces |N|>3^q0/2.
For the no-OO compiler with final E-run at least three, W(0)<1/4 and
|N|<(5/4)*2^P. A nontrivial compatible splice of this form consequently
requires2^P>(2/5)*3^q0. Dense native suffixes, additional odd letters,
and different original B are outside this particular restriction.

## Why maximal seventeen-cycle prefixes lose depth

At center -1229/217 take A=13103,k=8,H=3r. An odd integer B whose
U orbit reaches the17 cycle has a certified head of length a and
o odd letters ending at cycle value C. The cycle has length11 and7 O.
For c in {1,2,3} put

    j=floor((3r-8-a)/11), b=3r-8-a-11j,
    s=v3(c*A), q0=2r+6-s, q=q0-o-7j,
    eta=(c*A/3^s)*2^b/3^q-C.

This is the exact rational state after the head and j periods whenever
the prefix is native and q>0. It has length3r-8-b. A rational with
reduced denominator3^q needs at least q O letters before becoming an
integer: each O lowers that exponent by exactly one, and E does not
change it. Therefore reaching -1 inside M=3r+L-8 requires q<=L+b.
For each fixed head, increasing r by11 fixes b and raises q by one.
No finite collection of these maximal prefixes covers all r at fixed L.

The complete finite palette of41 odd B<=255 reaching that cycle, with
the three c choices, first has no suffix to -1 at r=327. All123 exact
native paths there become nonnegative. Across r=24,...,600 it misses
221 values, with no capped path. This is only a statement about that
palette. The two-odd/three-letter shadow in L5506 repairs the same
center uniformly; a denominator-only recursion was not required.

## A one-period approximation can spend all its depth

A p-block period with one OEO and p-1 OOE has reduced denominator
D=9^p-8^p. Indeed its fixed point differs from -5 by a numerator
2*9^i*8^(p-1-i), coprime to D. Agreement through the H phase,
EOOO and exactly that period supplies L=3p+4. At p=25, L=79 but
k=ceil(log2 D)=80, so M=H-1. This closes only that one-period
approximation, not deeper actual guards or changed centers.
