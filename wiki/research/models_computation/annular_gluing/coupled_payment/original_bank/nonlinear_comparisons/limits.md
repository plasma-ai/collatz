---
name: research/models_computation/annular_gluing/coupled_payment/original_bank/nonlinear_comparisons/limits
title: "Limits of arithmetic separation and quadratic persistence"
desc: "Exact source alignment, resultant witnesses, two-place bounds and bounded rational controls isolate the missing uniform root-avoidance input."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Limits of arithmetic separation and quadratic persistence

***

## Algebraic persistence is not automatic

For two genuine quadratic comparisons Psi and Phi with X-degrees d,d',
their resultant in Z has degree at most 2d+2d'. If they match the same
word to orders N,N', substituting that word in the resultant identity
gives order at least min(N,N') at zero. A common component follows
only if this vanishing order exceeds the degree bound. The cheap degree
range d approximately 3N/8 does not meet that inequality.

The exact retained length-84 word has one positive integer original.
On its prefixes of lengths 24,32,40, comparisons of degrees 9,12,15
give nonzero successive resultants with (order,degree)=(24,42) and
(32,54). Both pairs are coprime over Q(X)[Z]. No source changes between
the prefixes. The evidence retains their original, words and coefficients.

Even source alignment is insufficient for this finite inference. The
infinite positive 3/2 ceiling path from 1 has pairs of affordable rows
with T_i<2^N/4 and D_i(1)=0 whose nonzero resultants are as follows.

| N | Order at zero | Degree | Value at X=2/3 |
| --- | ---: | ---: | ---: |
| 48 | 48 | 72 | 0 |
| 84 | 84 | 124 | 0 |
| 128 | 130 | 280 | 0 |

For quadratics aZ^2+bZ+c and dZ^2+eZ+f the replay evaluates
(af-cd)^2-(ae-bd)(bf-ce) coefficient by coefficient. The common
evaluated source root merely gives a rational root of this nonzero
resultant. These finite examples do not refute a stronger eventual
stabilization theorem or a theorem restricted to a target native ratio.
They refute the automatic finite factor inference from the listed data.

## Two-place smallness does not force a transverse row

For linear comparisons BF_N-A=0 modulo X^N, put u=Q/P,
U=P^d B(u), V=P^d A(u), T=P sum |b_j|Q^j P^(d-j).
Let F be the infinite binary series, xi=Y+(R/P)F(u), and assume
the actual positive source aligns: PYU+RV=0. The real tail gives

\[
|U|\le \|B\|_1 P^d u^N/\xi.
\]

Indeed, the coefficients of BF-A from order N onward have magnitude
at most ||B||_1, so its tail is at most ||B||_1 u^N/(1-u).
Substituting the alignment relation and 1-u=R/P gives the formula.
Affordability T<Q^N/(Y+1), together with T>=P Q^d||B||_1, then gives

\[
|U|<\frac{Q^{2N-d}}{P^{N-d+1}(Y+1)\xi}.
\]

For P<Q^2, the numerator-to-denominator exponential factor is at
least (Q^2/P)^N. For fixed Y,xi and large N, this bound exceeds
one for every d<N. Therefore these two estimates alone cannot force
the integer U to vanish. This is a limitation of the displayed bound,
not a refutation of sharper source-sensitive estimates.

The dual-functional formulation supplies no extra premise: D_Y/Q^N
is integral on the comparison lattice, and every row with
|D_Y|<Q^N is already in its kernel. Similarly, the past-window
identity is the same recurrence written modulo P^k:

\[
Q^k y_{n+k}=P^k y_n+R\sum_{i<k}e_{n+i}P^{k-1-i}Q^i.
\]

Equal future blocks giving Q^k divisibility of a state difference also
give P^k divisibility of the corresponding endpoint difference by this
identity. It is not a second independent resource.

## Bounded rational members and the source distinction

Write f_e(y)=(Py+Re)/Q. Then
f_(1-e)(-1-y)=-1-f_e(y), so the full 2-adic native language is
invariant under y->-1-y. Negative ordinary integers at most -2 are
paired with positive ones. The original cosets for 243/128 and
2187/2048 are not assumed invariant under this reflection.

For a periodic word of period h, its 2-adic value is the rational number

\[
z=-\frac{R\sum_{i<h} e_i P^{h-1-i}Q^i}{P^h-Q^h}\in[-1,0].
\]

The numerator lies between zero and P^h-Q^h. An eventually periodic
word gives the same rational value in its real and 2-adic geometric
evaluations; its real orbit is bounded and xi=lim y_n(Q/P)^n=0.
This equality of the two evaluations is not asserted for arbitrary
infinite binary words. The alternating 9/8 member is -8/17; the
constant members are 0 and -1. A source exclusion must use that one
ordinary positive integer follows all prefixes, not merely that a word
has a 2-adic value or a bounded real companion.

No new implication to an external open problem is established by these
calculations. The exact native nearest-integer reformulation remains
that of L9327, with positivity and cosets retained. For nonintegral
lambda, the fractional-part sequence of xi lambda^n is not iteration
of x->lambda x modulo 1: xi=0 and xi=1 already have equal current
fractional parts and different next ones. No beta-transformation or
finite-union avoidance theorem is imported here.
