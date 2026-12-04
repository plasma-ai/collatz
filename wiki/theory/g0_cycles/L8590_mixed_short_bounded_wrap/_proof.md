---
name: theory/g0_cycles/L8590_mixed_short_bounded_wrap/_proof
desc: "Logarithmically short bounded wrap arcs have controlled joint content."
tags: []
sources: []
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8590_mixed_short_bounded_wrap/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|the original family, actual normalizers and fixed-recipe event conventions]] and [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the mixed source law]]. All deductions below have author standing. No external theorem is imported.

For every fixed A0, all nonzero ORIGINAL
bounded members whose circular active support has length L<=A0 log(K+2)
and crosses the closing row have joint full-affine ternary content
O(L+log K), with probability 1-o(1). This includes pair reductions and
inactive anchors. It does not control their individual carriers by itself.

To prove it, first remove formal content from the ORIGINAL triangle; an
equal-height presentation must become its primitive pair BEFORE the bounded
perturbation is added. In a genuine three-height wrap recipe, the actual
triangle gcd is 2^g-1 with g at most the absolute height difference of its
same-side pair, hence g=O(L). There are O(L) possible g, not exponentially
many arbitrary divisors. After retaining this g and the actual bounded
primitive division, Q times the whole form is R(Q)X+C(Q), of degree at
most two and coefficient height O(L). Pair-based bounded forms have bounded
coefficients and degree at most one here. If R=C=0 identically, the form is
zero and is excluded. Otherwise choose a nonzero polynomial, clear its
bounded-height rational denominator, and apply PCE to the exterior type
bits. There are B=M-O(log K) such bits. The fixed local words and proposed
weight/gcd recipes are conditioned on; realization is left as an event.

There are only a fixed power of log K choices of these end labels, proposed
weights, g and p,q. PCE thus gives O((log K)^C/sqrt(K)) total failure for
an O(L+log K) threshold. Powers of Q cost no ternary valuation. This proof
does not presume that a common root is dyadic, or that it is rare merely
because some part of the support arc is long.

If a cancelled presentation label is inactive, it is either irrelevant to
the primitive pair or is the bounded anchor at the height of an active
replacement label. The latter is at bounded nonclosing temporal distance
from that active label. Expanding the displayed support by this fixed
constant therefore includes every needed presentation label without
altering the logarithmic count or the content estimate.
