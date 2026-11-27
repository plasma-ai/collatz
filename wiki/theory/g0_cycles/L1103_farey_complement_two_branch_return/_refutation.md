---
name: theory/g0_cycles/L1103_farey_complement_two_branch_return/_refutation
title: "The complementary Farey window need not have two return types: refutation"
desc: "Complete author argument with its hypotheses, controls, and remaining scope limits."
tags: []
sources: []
created: "2026-10-24T00:00:00Z"
updated: 2026-10-24T13:00:36Z
---

# The complementary Farey window need not have two return types: refutation

***

Take (A,K,h,u)=(27,17,12,19). Then Ah-Ku=1,
2^u<3^h, and 2^A>3^K, so the cell satisfies every stated hypothesis.

Let R move r to r+A modulo K on {0,...,K-1}. At (27,17), the
complementary window of length K-h=5 is r=0,...,4. Direct first return gives:

| start r | next r | odd steps | shortcut steps |
| --- | --- | --- | --- |
| 0 | 3 | 2 | 3 |
| 1 | 4 | 2 | 3 |
| 2 | 1 | 5 | 8 |
| 3 | 2 | 5 | 8 |
| 4 | 0 | 3 | 5 |

There are three types, with multipliers 3^2/2^3, 3^5/2^8 and
3^3/2^5. These are not just the two claimed parent blocks (19,12)
and (8,5). The map is not a two-interval rotation on this window.

One can repair the dynamics by keeping all three branches, or by
choosing genuine Euclidean induction intervals. Neither repair changes
the full product: the odd counts sum to 17, the shortcut counts to 27,
and the product remains 3^17/2^27. Composing each affine branch retains
that identity for every source and every orbit. The cycle's conductor
remains Delta. A smaller count of displayed vertices does not decrease
K, the total number of odd multipliers. Iterating this grouping all the
way to one vertex leaves the original fixed-point equation at that
vertex; a one-vertex grouped system is not the trivial Collatz cycle.

The corrected induction thus supplies a representation. Its missing
arithmetic link is precisely a replacement of the composed branches
by an admissible smaller object without merely retaining all the old
exponents in the branch labels.
