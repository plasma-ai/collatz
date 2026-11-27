---
name: theory/g2_divergence/L8775_h2_bounded_core_contours/_proof
title: "Bounded-core contours of a divergent H2 grand orbit are finite: argument"
desc: "Author-recorded argument, with exact hypotheses and controls."
tags: []
sources: []
created: 2026-10-28T01:20:09Z
updated: 2026-10-28T01:20:09Z
---

# Bounded-core contours of a divergent H2 grand orbit are finite: argument

***

Use [[theory/g2_divergence/L8774_lossless_odd_spine_graph/_index|L8774's exact quotient and inverse depth bound]]. Divergence and
cofinally bounded complete envelopes are invariant under a finite literal
join, so every representative in $G$ has the stated future behavior.

First a forward spine ray cannot stay forever within $U\leq K$. If it did,
its depths $D_i$ would tend to infinity. Indeed a divergent orbit of one
positive integer tends to infinity: any bounded subsequence repeats an
integer, forcing an eventual cycle. At bounded $U$ and bounded $D$ all spine
points are bounded by $3^D K-1$, contradicting divergence.

Eventually $D_i\geq1$. Just after the last even point of such a spine,

$$T(p_{D_i})+1=(3^{D_i}U_i+1)/2$$

is not divisible by three. This next literal point is therefore the canonical
start of the next spine, with depth $D_{i+1}$. From a point of current depth
$d$ in the present spine, it is exactly $d+1$ steps away. The complete future
envelope at that point is consequently at least

$$3D_{i+1}-2(d+1).$$

If that envelope were at most $M$, its current value would also give
$3d\leq M$. The displayed lower bound tends to infinity uniformly over
$d\leq\lfloor M/3\rfloor$. Hence no fixed $M$ supplies cofinally bounded
envelopes, a contradiction. Merely having shallow instantaneous depth would
not suffice: every spine ends at depth zero.

Fix a vertex in a connected contour. Its forward ray exits after a finite
segment. There are no directed or undirected cycles in this grand orbit's
quotient: a cycle in a functional graph would give an eventually periodic
ordinary orbit, contradicting divergence. Thus every other contour vertex
is an inverse ancestor of that finite segment. Choose $H$ at least its
largest depth and satisfying $3^{H+1}\geq K2^{H+1}$. L8774 bounds every
such inverse path by $H$. This leaves finitely many integer pairs, proving
finiteness. The use of a single ordinary integer, rather than changing
finite lifts, is essential to the divergence argument.

The finite connected contour is a tree. Since every vertex has one forward
edge, and its tree has $|F|-1$ internal edges, exactly one forward edge exits.
There are $D(v)+1$ inverse ports at $v$. Subtracting the $|F|-1$ internal
edges from their sum gives

$$\sum_{v\in F}(D(v)+1)-(|F|-1)=1+\sum_{v\in F}D(v)$$

incoming boundary edges. This is only a counting identity. It gives no bound
on their cores and no descent.

**Dependency roles.** L8774 supplies all port identities and the inverse
depth bound. The complete-envelope convention agrees with L4506; the proof
above uses its displayed definition directly. L8777 shows why finite
contours and their boundary counts alone do not force prompt original payment.

**Controls.** The statement assumes divergence, so it does not exclude the
signed or quinary cycles. Its structural compactness argument admits native
analogues; it is not the missing positive-three forcing inequality.
