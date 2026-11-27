---
name: theory/models_computation/L5120_short_block_integer_rigidity/_proof
title: "Finite proof of short-block integer rigidity"
desc: "An exact parity decoder and exhaustive truth tables leave only coordinate projections on starts through 27."
tags: []
sources: []
created: 2026-10-26T08:11:11Z
updated: 2026-10-26T08:11:11Z
---

# Finite proof of short-block integer rigidity

If the ones of a binary sequence b occur at positions d_0<d_1<...,
define its 2-adic realization by

\[
\Phi(b)=-\sum_j\frac{2^{d_j}}{3^{j+1}}.
\]

The sum is finite when b has finitely many ones, and otherwise converges
2-adically because d_j tends to infinity. Its parity is b_0, and
T(Phi(b))=Phi(shift(b)), by separating the initial bit. Conversely,
iteration of the inverse branch equations determines x modulo 2^N from
its first N bits. Thus the itinerary and realization are inverses, and
sliding a projection by j coordinates gives exactly T^j. This establishes
global positive integrality and period preservation for the proposed
survivors.

For the other direction, a globally positive-integer-preserving rule must
preserve positivity and integrality on each actual start n=1,...,27.
Direct iteration of each such n reaches {1,2}. The checker retains the
finite parity prefix and the full two-periodic tail, with a cap that raises
an error if termination is not observed.

Encode a width-k rule by the integer mask whose bit at address
sum_j b_j 2^j is f(b_0,...,b_(k-1)). Enumerating masks
0 through 2^(2^k)-1 enumerates all rules without omission.
Apply each rule to the prefix and to the periodic tail, using cyclic
wraparound on the tail. Its affine cyclic realization is exact: for a
periodic output word of length ell, start B=0, r=0 and, at each one in
position i, replace B by 3B+2^i and r by r+1. The realization is
B/(2^ell-3^r). Here ell=2, so the denominator is nonzero.

Undo the transformed prefix from right to left, replacing y by 2y at a
zero and by (2y-1)/3 at a one. This is precisely Phi applied to the
complete output itinerary. Reject the mask whenever this exact rational
is nonpositive or has denominator greater than one.

The exhaustive survivors, recomputed by the executable evidence, are:

| Width | Number of masks | Last tested start | Surviving masks |
| --- | --- | --- | --- |
| 2 | 16 | 9 | 10, 12 |
| 3 | 256 | 27 | 170, 204, 240 |
| 4 | 65536 | 27 | 43690, 52428, 61680, 65280 |

These are exactly the coordinate projections, as is checked from their
truth tables. A width-one rule can be padded to width two, so it has only
its coordinate projection as a survivor. For widths two through four,
eliminating every other rule at a necessary finite test proves the forward
implication. The earlier global argument proves that the survivors really
work on all positive integers. This last step does not extrapolate from
the finite sample.

The checker also compares two exact decoders on 636 rule/start pairs and
checks their successor identities. Those checks support the implementation;
the exhaustive enumeration, not the 636-pair sample, performs the full
classification. This is an author-recorded computational proof.
