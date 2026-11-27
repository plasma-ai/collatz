---
name: theory/g0_cycles/shifted_gcd/L2767_bounded_expanding_component/_proof
title: "Bounded pairs leave an expanding return component"
desc: "Author-recorded proof of L2767."
tags: []
sources: []
created: "2026-10-27T23:55:44Z"
updated: 2026-10-28T00:02:01Z
---

# Bounded pairs leave an expanding return component

***

Let A=S(1,-56) and B=S(2,-88). The complete input
`forced_return_covers.json` in the shared evidence contains the following covers.

| State | Rejecting leaves | Other exits | Internal transitions |
|---|---:|---|---|
| A | 98 | S(5,11356), S(4,1116), S(1,4), S(3,124) | A to B and A to A |
| B | 20 | S(3,124) | B to A |

Every exit has the L2766 eventual-coalescence property. Every leaf is an exact
dyadic cylinder u=r modulo 2^b. Its paired physical words are retained.
The replay checks disjointness, total mass one, every ordinary numerator row,
exact valuation, equal clock and every canonical endpoint. Finite disjoint
cylinders of total mass one cover every ordinary input. No unresolved leaf
is discarded.

The only internal edges have these complete low-coordinate maps and domains:

| Edge | Rows | Map | Input cylinder |
|---|---:|---|---|
| A to B | 7 | (2187u+4180)/8192 | u=6276 modulo 8192 |
| A to A | 11 | (177147u+336205)/131072 | u=51881 modulo 131072 |
| B to A | 4 | 81u/16 | u=0 modulo 16 |

Use the integer potential W_A(u)=u and W_B(u)=4u. The coefficients of u
in W_target(R(u))-W_source(u) are respectively 139/2048, 46075/131072
and 17/16; all constant terms are nonnegative, and the gain is strictly
positive throughout each permitted positive cylinder. The replay also checks
the exact integer value of the potential on each domain.

If the two paths are bounded and infinite, they cannot stay forever in this
component: the potential would be a bounded strictly increasing integer.
Canonical high-sibling replacement decreases the positive replaced coordinate
and leaves its successor unchanged, so it does not invalidate boundedness.
Every exit forces eventual equal-clock coalescence. This proves the assertion.
Distinct phases of a primitive cycle cannot coalesce, because F permutes that
cycle. The same sibling identity transfers the bounded conclusion through any
fixed finite number of high-sibling lifts.

The corresponding low-sibling transfer is also legitimate when used finitely:
a bounded-coalescence theorem at S(l-2,a-15*8^(l-2)) implies one at S(l,a),
for l>=2. Replace the first input u by 64u-15 and observe
8^l u-a=8^(l-2)(64u-15)-(a-15*8^(l-2)). The altered input has the same
successor. Repeatedly enlarging a low predecessor in an unfinished rank
argument is not automatically bounded and is not justified by this implication.

The increasing potential does not prove that every decreasing real potential
is impossible: 1/W decreases and is bounded below by zero. It is not a
well-founded rank. No exclusion of all infinite expanding paths is asserted.
