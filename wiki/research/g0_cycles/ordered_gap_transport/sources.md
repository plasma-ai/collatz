---
name: research/g0_cycles/ordered_gap_transport/sources
title: Selected primary rounding and matching inputs
desc: >-
  Identifies the exact inspected Gomory and Hall statements, limits the
  source claims to the read pages, and gives self-contained derivations of
  the rounding and finite matching facts consumed by the comparison.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# Selected primary rounding and matching inputs

Gomory, *Outline of an algorithm for integer solutions to linear programs*,
Bulletin of the American Mathematical Society **64** (1958), 275–278,
[DOI](https://doi.org/10.1090/S0002-9904-1958-10224-4), was inspected in
the page-image reprint on pp. 83–86 of *50 Years of Integer Programming
1958–2008*, available in this
[university-hosted primary reprint](https://www.cs.uleth.ca/~benkoczi/OR/read/gomory-cut-byGomory.pdf).
The consumed content is the fractional-row constraint and its integer-validity
argument, original pp. 276–277, equation (3). Original pp. 275 and 278 were
also inspected for scope. The announcement expressly defers the finiteness
proof. No finite-rank or uniform cut-complexity theorem is imported here.

Here is the entire rounding fact needed. If $a\cdot x=b$ with integer
$a,b$ and nonnegative integer $x$, write each coefficient as
$a_j=dq_j+r_j$, $0\le r_j<d$. Then
$\sum r_jx_j=b-d\sum q_jx_j$ is a nonnegative integer with residue
$b\bmod d$. It is at least that residue. This proves the exact cut used
in the comparison, including negative coefficients.

Hall, *On representatives of subsets*, Journal of the London Mathematical
Society **10** (1935), 26–30,
[DOI](https://doi.org/10.1112/jlms/s1-10.37.26), is held with a
[[../library/hall_1935_representatives_subsets/theorem_1|reconstruction of
Theorem 1]]. The canonical transcription and printed pp. 27–29 were read,
including the forced-intersection lemma and the proof of Theorem 1. The
consumed specialization is a finite bipartite graph: a matching covers its
left vertices if and only if every left subset has at least as many
neighbors. No infinite-family theorem or convex-neighborhood hypothesis is
used.

For completeness, a separate finite proof suffices here. Necessity follows
by restricting an injective matching to any left subset. For sufficiency,
take a matching of largest size. If it misses a left vertex, explore all
alternating paths from that vertex, traversing unmatched edges to the right
and matched edges back to the left. A reached unmatched right vertex would
give a larger matching by reversing a shortest such path. Thus every reached
right vertex is matched. If $S$ is the reached left set, all of $N(S)$ is
reached, and its matched partners lie in $S$ excluding the initial unmatched
vertex. Conversely every other reached left vertex is such a partner.
Hence $|N(S)|=|S|-1$, contradicting the neighborhood hypothesis.

These two elementary derivations are author checks of the exact imported
facts. They do not constitute an independent whole-paper audit. L2161
actually exhibits its matching, so its neighborhood conclusion needs only
the necessity direction.
