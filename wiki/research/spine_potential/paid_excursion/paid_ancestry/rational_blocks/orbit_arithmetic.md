---
name: research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/orbit_arithmetic
title: "Ordinary-source arithmetic and its limits"
desc: "Reflection, anchors, two-sided windows and periodic comparison preserve exact source costs without forcing a useful recurrence."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Ordinary-source arithmetic and its limits

***

These elementary author calculations concern 8v'=9v+e, e in {0,1}.
They retain one ordinary positive source. They do not prove exclusion
of an infinite tape or an upper price for changing odd cores.

## Reflection and anchors

The affine reflection v -> -1-v exchanges e with 1-e. Hence excluding
positive ordinary infinite tapes is equivalent to saying that the integer
points of the 2-adic survivor set are exactly {-1,0}. Both are fixed:
e=1 at -1 and e=0 at 0. They correspond to the normalized negative native
three-cycle. This internal symmetry is not an automatic positive-source
transport to 3x-1.

The anchor k_n=(v_n+e_n)/8=(v_(n+1)+e_n)/9 is integral and obeys

    v_n=-e_(n-1) mod 9, n>=1,
    8k_(n+1)=9k_n+e_(n+1)-e_n,
    72 divides v_n(v_n+1), n>=1.

The anchor recurrence follows by substituting the two displayed
expressions at successive steps. The product divisibility follows from
v_n being 0 or -1 modulo each of 8 and 9. None supplies an unweighted
source charge.

## Two-sided determination and its boundary

Future k symbols determine v_n modulo 8^k; the preceding k symbols
determine it modulo 9^k. If v_n<72^k, the CRT representative is the
actual positive integer. But a center must satisfy n>=k. With
B_0=v_0+1 and rho=9/8, the centers before
(k log72-log B_0)/log rho therefore number only

    (log72/logrho-1)k-O_(v0)(1),

whose coefficient is 35.309695... per length-2k window. Omitting the
initial k boundary gives the unsupported larger coefficient.
The exact one-sided statement is stronger and simpler to use: equal
length-l factors at i<j give

    8^l divides v_j-v_i>0,
    8^l<=v_j-v_i<B_0 rho^j.                               (AR)

Thus the available complexity slope is log8/logrho per symbol.
Centering does not improve it: the cost of shifting the source to the
center cancels the apparent extra 9-adic precision. The
[[research/spine_potential/paid_excursion/paid_ancestry/block_obligations|source-paid complexity bound]]
retains its exact quantifiers.

## Periodic comparators

Write beta=8/9 and F(z)=sum e_j z^j. Infinite ordinary admission gives
F(beta)=-9v_0 in the 2-adic metric. For a prefix U V, with lengths a,b,
compare it with the eventually periodic series

    R=P_U(beta)+beta^a P_V(beta)/(1-beta^b).

The exact prefix/tail decompositions give, for E=F(beta),

    E-R=9 beta^(a+b)(v_a-v_(a+b))/(1-beta^b),
    9^a(9^b-8^b)(E-R)=9*8^(a+b)(v_a-v_(a+b)).

Thus the displayed elementary rational-approximation bound is precisely
AR, with every source and endpoint retained. For an actual additional
matching length l, it requires 8^l<B_0 rho^(a+b). No theorem here forces
enough repetitions to contradict it. This does not prohibit a stronger
Diophantine method with additional input. The evidence checks 300 exact
modular identities using two states of the same admitted original.

## Conditional consequences and scope

[[theory/spine_potential/paid_excursion/L11400_nine_eighths_interval_consequence/_index|Binary 9/8 exclusion implies fractional-part span at least 2/17]],
and forbids eventual containment in every [s,s+1/8), 0<=s<=7/8.
L529 implies the native exclusion, so it implies these statements.
The direction is conditional; no converse or classical 3/2 consequence
is asserted. No strongest-literature or novelty claim is made.

Aperiodicity implies unbounded counts of both symbols, not positive
density. One infinite source contributes order log X orbit points below
X; this is not an O(log X) census of all infinite sources. Elementary
admission counting gives only at most 2X^(1/3), by choosing 8^L>X.
Also, an X^o(1) upper error need not tolerate that orbit lower bound:
sqrt(log X) is subpower and o(log X). These distinctions matter when
turning a counting identity into an exclusion.

The sharp endpoint error E_L differs from the admission count by a bounded
quantity, so their strict upper slopes are equivalent. The Fejer upper
bound is a distinct sufficient supplier; no reverse implication from
sharp count to Fejer mass is proved. The
[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/signed_counting|signed counting construction]]
and [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/hankel_price|weighted Hankel construction]]
retain these gaps rather than treating a limited obstruction as a
prohibition on an entire class of arguments.
