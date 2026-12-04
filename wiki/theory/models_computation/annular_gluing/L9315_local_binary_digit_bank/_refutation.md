---
name: theory/models_computation/annular_gluing/L9315_local_binary_digit_bank/_refutation
title: "Exact dual refutations of local binary banks"
desc: "Rational summation certificates and a de Bruijn reweighting argument at the three specified feature scopes."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# Exact dual refutations of local binary banks

***

## Feature vectors and the dual contradiction

For base 128, use 256 coordinates recording each digit count separately in
each phase, followed by two phase-indicator coordinates. The positive
integer's canonical expansion has no leading zero. For binary windows
of width w use 2^(w+1) separate phase-pattern counts, followed by the same
two phase indicators. Count every contiguous window in the padded word
0^(w-1)bin(k)0^(w-1), where bin(k) begins with 1.

Let F_i and F_i' be the feature vectors at a native source and target.
The retained certificates give positive rational weights lambda_i with

\[
 \sum_i\lambda_i=1,\qquad
 \sum_i\lambda_i(F_i-F_i')\le0
\]

in every digit coordinate. The two phase-coordinate totals are exactly
zero, so their unrestricted real constants do not affect the weighted
drop. Thus for nonnegative digit weights,

\[
 \sum_i\lambda_i\bigl(V_i-V_i'\bigr)\le0.
\]

If every required unit-drop inequality held, the same sum would be at
least1. This is a contradiction.

The exact certificate dimensions are:

| Features | Atoms | Coordinates | Strictly negative totals |
| --- | --- | --- | --- |
| Base128 digit counts | 245 | 258 | 13 |
| Ordered width 4 | 18 | 34 | 7 |
| Ordered width 8 | 258 | 514 | 19 |

The checker reads the positive rational atoms, reconstructs the target
from 128k'-243k=delta'-delta, and verifies the native coset 106 modulo 115.
It computes every coordinate count and weighted sum anew. The maximum
denominator in the base 128 certificate has 134 decimal digits; the
calculation uses rational arithmetic without rounding.

## Signed window weights bounded below

Fix a phase and width w. View the weight of a w-bit window as the weight
of an edge in the binary de Bruijn graph on (w-1)-bit vertices. If this
graph had a negative directed cycle, start a binary integer with1,
follow a path to that cycle and repeat it arbitrarily many times.
Append 14 bits to put k in any fixed legal native residue modulo
14720=115*128. This is always possible because 2^14>14720: the appended
integer can be the least nonnegative representative of the required
residue. Append the prescribed trailing w-1 zero padding.

The entry and exit costs are bounded independently of the repetitions,
and the cycle cost tends to minus infinity. The resulting positive
integers all have legal native signed successors in the chosen phase.
This contradicts the assumed lower bound for V. Hence neither phase
graph has a negative directed cycle.

Introduce a new source with zero-weight edges to all vertices and let
h(v) be the shortest-path distance. Finiteness and absence of negative
cycles give finite h. Reweight each edge u->v by
weight(u,v)+h(u)-h(v), which is nonnegative. The padded path starts and
ends at the all-zero vertex, so its total weight is unchanged. Therefore
any globally lower-bounded signed window score is represented by
nonnegative weights of the same width. The already checked duals refute
these forms for w=4 and w=8 as well.

## Native integrality and scope

For each atom set y=128k-delta and n=(36y-251)/115. The checker replays
the five literal valuations 12112 when delta=1 and 11212 when delta=0,
and verifies the exact target odd integer. These are actual native
finite transitions, not rational or2-adic shadows.

Different atoms may have different originals. This is legitimate in a
contradiction of one universal fixed-coefficient inequality; no infinite
orbit is obtained by joining them. The proof is not an exclusion of all
local widths or all source-dependent banks. Native3n-1 and5n+1 cycles
are not transferred into the native 3n+1 domain. Their role as controls
is to forbid unconditional time payment from bounded mass alone.
