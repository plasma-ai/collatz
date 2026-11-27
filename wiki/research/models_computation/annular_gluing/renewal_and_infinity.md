---
name: research/models_computation/annular_gluing/renewal_and_infinity
title: "Renewal, boundary measures, and the affine defect"
desc: "Immediate deep renewal, rational and non-atomic shadow models, and the exact limitation of the empirical escape reformulation."
tags: []
sources: []
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Renewal, boundary measures, and the affine defect

***

Use S and j from the [[research/models_computation/annular_gluing/_index|annular sketch]].

## 1 The renewal delay/depth premise is false

Write n+1=2^t*u with u odd, t>=2. The initial valuation-1 run has t-1
steps, and its last point is 2*3^(t-1)*u-1. The next valuation is

    b=1+v2(3^t*u-1).

When b=2, the new point and its trailing-one depth are

    n'=(3^t*u-1)/2,
    t'=v2(3^t*u+1)-1.                              (5)

The expression v2(3^(t-1)*u+1)-2 does not give this renewed depth. For example,
27 has t=2,u=7 and 27->41->31 gives t'=5 by (5).

For every k>=1 set

    n_k=(2^(6k+2)-13)/9.

This is a positive odd integer, because 2^(6k)=1 mod 9, and

    v2(n_k+1)=2,
    n_k -> (2^(6k+1)-5)/3 -> 2^(6k-1)-1

has valuations 1,2. Its new trailing-one depth is 6k-1 and its next
valuation-1 run has length 6k-2. The annuli of those first three points are
6k-2, 6k-1, 6k-2. Thus this witness also occurs exactly at an annular
return, not just in an unrelated valuation word.

The first instances are 27->41->31 and 1819->2729->2047. The script checks
the formula and all the subsequent valuation-1 steps for 1<=k<=24.

This refutes a uniform refractory interval longer than one intervening step,
and any bound on renewed depth depending only on the old depth and that
one-step gap. It does **not** refute an amortized estimate depending on the
original integer and its full intervening arithmetic history. In this family
the original integer grows with k, and log n_k already pays a depth of this
size. The missing input is precisely the repeated, anchored budget, not the
elementary fact that each individual shadow ends.

## 2 Known negative integer cycles do not exhaust the infinity obstruction

The valuation word (1,1,2) has the 2-adic rational cycle

    -19/11 -> -23/11 -> -29/11 -> -19/11,

of average valuation 4/3. It is not one of the three negative integer cycles
at the integer centers -1, -5, and -17. Positive integers congruent to -19/11 modulo 2^b
shadow it for arbitrarily many prescribed repetitions. The exact screen uses
b=8,16,32,64; at b=8 the start 231 follows the word 112112.

There are also non-atomic low-rate invariant measures, without importing an
ergodic theorem. On odd Z_2 the inverse branches

    h_a(y)=(2^a*y-1)/3, a=1,2,

are strict contractions into disjoint cylinders. Infinite words in {1,2}
therefore code a compact set on which S is the shift. Push forward the fair
Bernoulli measure on these two letters. It is S-invariant, has no atoms, and
has mean valuation 3/2<log2(3). The measure of sufficiently deep neighborhoods
of any fixed finite list of periodic points tends to zero.

This is a countermodel to excluding low-rate boundary measures by controlling
only a finite list of periodic centers. It is not a positive-integer divergent
orbit. A theorem about arbitrarily many periodic approximants or about the
actual empirical measures of integer orbits is not refuted by it, but neither
is such a theorem supplied here.

## 3 The empirical-measure equivalence survives, with a proof of its interface

For an unbounded integer orbit, no point repeats. Otherwise the orbit would
be eventually periodic and bounded. Thus n_t tends to infinity, not just along
a subsequence. Set alpha=log2(3), epsilon(n)=log2(1+1/(3n)). The exact identity is

    log2(n_N/n_0)=N*alpha-sum_(t<N) v(n_t)+sum_(t<N) epsilon(n_t).       (6)

Here epsilon(n_t) tends to zero. Consequently the empirical means of v are
at most alpha+o(1). The empirical probability measures on odd Z_2 have weak
limit points. For each M, min(v,M) is continuous, including at -1/3 where
v is infinite. Passing to the limit and then increasing M gives

    integral v dmu <= alpha.                         (7)

In particular mu has no mass at -1/3. Invariance needs this detail because
the accelerated map is discontinuous there. Truncate to v<=M, where S is
continuous, and bound the empirical discarded mass by its mean valuation
divided by M. For any bounded continuous test function the resulting error
tends to zero as M tends to infinity. The empirical telescoping identity then
gives S_*mu=mu.

Conversely, if all integer orbits are bounded, each is eventually periodic.
For a positive cycle of length r with total valuation A, the product identity
gives 2^A=product(3+1/n_i)>3^r. Its unique limiting cycle measure therefore
has mean valuation greater than alpha. This proves the following equivalence:

    No weak empirical limit of any positive-integer orbit has mean <=alpha
    if and only if no positive-integer orbit is unbounded.

This excludes no nontrivial positive cycle. It remains an equivalent escape
condition, without a new arithmetic supplier. A low-rate invariant measure
need not be realized by a positive-integer orbit; that distinction is the gap.

## 4 The asserted homogeneous sub-action is false on an actual small orbit

Replacing the exact defect by

    c_h(n)=1+kappa*(alpha-v(n))

loses kappa*epsilon(n). It does not construct a valid unit-descent potential.
This is an explicit failure even on 3->5->1, for kappa=4. Let u(n) be the
supremum of the homogeneous prefix sums, including the empty prefix, and put
V(n)=kappa*log2(n)+u(n). The
homogeneous tail after 1 has negative increment, so it cannot increase that
supremum. Exponentiating base 2 gives exactly

    2^V(3)=6561/8, 2^V(5)=625,

so the required inequality is 6561/8>=1250, which is false. In fact

    V(3)-V(5)=1-4*log2(10/9)<1.

Keeping the exact defect c(n)=1+kappa*log2(Sn/n) repairs this example and
gives the exact prefix formula, where sigma(n) is the first hitting time of 1
(infinity when there is no hit),

    V(n)=sup_(0<=t<=sigma(n)) [t+kappa*log2(n_t)].     (8)

But finiteness of (8) on all positive integers is equivalent to C: along any
orbit avoiding 1 the expression is at least t. On a positive nontrivial cycle,
the exact defects sum to the positive cycle length even though the homogeneous
valuation average exceeds alpha. Thus neither dropping the affine term nor
the empirical escape condition alone closes the global cohomology problem.

**Post-mortem.** The local shadow bound is valid, but renewal is immediate and
arbitrarily deep. The proposed infinity route also has a missing coverage
argument for nonperiodic low-rate measures. Retaining the exact affine term
returns a well-defined finite-prefix construction, not a uniform bound. The
useful repair must remember the original integer through multiple renewals;
one-shadow estimates and a finite catalogue of negative cycles cannot do it.
