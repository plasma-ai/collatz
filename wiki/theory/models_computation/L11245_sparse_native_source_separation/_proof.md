---
name: theory/models_computation/L11245_sparse_native_source_separation/_proof
title: "Proof of fixed-support separation and the native nonzero guard"
desc: "An empty exponent interval gives a rational prefix gap; exact finite minima plus an omitted-tail bound sharpen the twelve-term case."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof of fixed-support separation and the native nonzero guard

***

Write beta=128/243 and divide W(r) by r^D. With at most s terms
the resulting expression is

    F=c_1+sum_(i=2)^s c_i beta^(u_i),
    0<u_2<...<u_s, abs(c_i)<=C, 128 does not divide c_1.

Among the s intervals (U_i,U_(i+1)], 0<=i<s, at least one contains
none of the at most s-1 positive exponents. Some exponents can be
beyond U_s; they do not affect this pigeonhole argument. For such an
empty interval let P be the sum of the terms with exponent at most U_i.
The integer N=243^(U_i)P is congruent to c_1*243^(U_i) modulo128,
so it is nonzero. Thus abs(P)>=243^(-U_i).

Every remaining exponent exceeds U_(i+1), and its total contribution
is at most

    sC beta^(U_(i+1))/(1-beta)
    < (11/5)sC beta^(U_(i+1)) <= 243^(-U_i)/2.

This estimate also applies when the last interval is empty: the tail
need not be empty. It follows that abs(F)>=243^(-U_i)/2>=c_s(C).
Multiplying by r^D proves the stated degree-uniform separation.

The leading guard cannot be replaced by primitivity. The sparse
primitive polynomial (128X-243)X^a+1, a>=1, has bounded coefficients and
value one at r, independently of its increasing degree.

## Transfer at the same infinite source

For an infinite native path, the recurrence gives the convergent real
coordinate theta=lim_i b_i r^(-i). Summing its bounded corrections
shows b_0-1<=theta<=b_0+1 and

    b_i=theta r^i-tau_i, abs(tau_i)<=1.

If W annihilates K sign windows, its evaluations E_j=sum_i w_i b_(i+j)
satisfy qE_(j+1)=pE_j through j=K-1. If E_0=0 then E_K=0, whence

    theta abs(W(r))<=norm1(W)r^(-K)<=sC r^(-K).

Since theta>=b_0-1>0, the separation gives the claimed necessary
inequality for a source zero. All the windows and E_K come from the
same infinite ordinary source. No sequence of different finite lifts
provides this hypothesis. This nonvanishing guard alone provides no
coefficient-height construction.

For K>=1, sign contact also makes sum_i w_i even, since every h_i
is odd. Thus every E_j is even and the integer contact conductor is
q^K dividing E_0/2. This explains the factor two when the guard is
combined with L11231's strict original-price consumer; the weaker
statement q^K divides E_0 alone would not justify that factor.

## Exact twelve-term enclosure

For s<=12 and U=90, let m_(s,U) be the minimum of
abs(1+sum c_i beta^(u_i)) over at most s terms, c_i in {-1,1},
1<=u_i<=U distinct. The evidence computes every comparison as an
integer with denominator 243^90. At each search node it permits
stopping, so the domain is at most s terms. The sum of the largest
remaining allowed powers bounds all possible corrections; pruning
when that cannot improve the incumbent therefore preserves the
global finite minimum. Both signs are explored in every retained
branch. An exhausted search limit is an error, never a certificate.

Removing terms beyond U changes any admissible expression by at
most beta^(U+1)/(1-beta). Consequently the unrestricted infimum is
at least m_(s,U)-beta^(U+1)/(1-beta). The exact computation for s=12
gives a lower bound strictly greater than 118/10^12. A minimizing
finite expression has nonconstant exponents
1,2,3,4,6,8,15,20,21,22,34 and signs
minus,minus,minus,minus,plus,plus,plus,minus,plus,plus,minus.
The exact fractions and witness are retained, and the checker verifies

    212*(118/10^12)*(243/128)^32 > 12.

Normalize the leading coefficient of a {-1,0,1} polynomial to one.
The enclosure and theta>=212 contradict the source-zero inequality
whenever D+K>=32. This finite-to-infinite implication is limited
to the stated support bound.

The 3x-1 cycle charts have zero homogeneous growing coordinate,
so the positive theta lower bound fails there. The 5x+1 cycle ratio
125/128 is less than one, so the geometric-tail argument does not
have the stated direction. The infinite ceiling-3/2 source has a
different ratio and conductor; the elementary type of sparse guard
does not terminate it. No control is excluded by the restricted result.
