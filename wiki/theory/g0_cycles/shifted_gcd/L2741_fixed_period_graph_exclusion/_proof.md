---
name: theory/g0_cycles/shifted_gcd/L2741_fixed_period_graph_exclusion/_proof
title: "A finite core list from the whole closing equation"
desc: "Author-recorded argument for L2741, with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T10:24:13Z
---

# A finite core list from the whole closing equation

***

A graph cycle with K edges and exponent sum E has 3^K<2^E: multiply its
positive-forcing rows, noting that at least one edge is not an exponent-one
edge. For the upper bound use n=2u-1. An even-u edge has
2nprime=3n+1<4n since n>=3. An odd-u edge has 2^e nprime<3n+1 and, more
precisely, has a negative odd additive forcing in these coordinates, so
2^e nprime<3n<4n. Multiplication gives 2^E<4^K. Since all exponents are
at least one, each is at most K. Exponent two is forbidden by the strict graph.

Fix such a word. Let C be the ordinary unit numerator and Z=(C+D)/2,
D=2^E-3^K. Each odd-edge forcing R is strictly below 2^(e-1)-1; the latter
is the forcing for the shifted unit recurrence. Its positive full cyclic
inverse therefore bounds every start by D u_s<Z_s.

Rotate to a maximum of K S_j-E j, so every prefix has nonpositive walk.
Let L be the initial run of ones. The first subsequent odd-edge vertex is
odd, so u_s=2^L c for a positive odd integer c. Thus every possible start is
on the finite list

    1<=c<Z_s/(2^L D),  c odd.

For a fixed word and c, every step is determined: exact multiplication by 3/2
on an exponent-one row, and the ceiling on every other row. Check parity,
the strict residual inequalities and the closing equality. This list is
complete without a height ceiling; no claim is made that the core stays small
along a permitted prefix.

The retained exact enumeration visits every word with nonpositive prefix
walk, the stated period and mean range, and letters in {1,3,4,...,K}.
Its counts are:

| K | Words | Excluded by the start bound | Words tested by cores | Odd cores tested | Largest integer core bound |
|---|---:|---:|---:|---:|---:|
| 3 | 1 | 1 | 0 | 0 | 0 |
| 5 | 4 | 4 | 0 | 0 | 0 |
| 10 | 435 | 433 | 2 | 2 | 1 |
| 17 | 443469 | 442942 | 527 | 719 | 5 |

None closes. The evidence re-executes the enumeration and pins these domain
counts as well as the absence of a closing path. Together with the reduction,
this is an author-recorded finite computational proof of precisely the four
periods. It is not independent review, a global acyclicity proof, or a claim
that a finite height census covers larger vertices.
