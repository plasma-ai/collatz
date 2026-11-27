---
name: theory/g0_cycles/L2133_normalized_source_flow_obstruction/_proof
desc: "Flow conservation on a deterministic return graph isolates its cycles; normalization exposes the denominator two of a source two-cycle."
tags: []
sources: []
created: 2026-10-27T03:11:31Z
updated: 2026-10-27T03:11:31Z
---

# theory/g0_cycles/L2133_normalized_source_flow_obstruction/_proof

***

Use incidence -1 at the tail and +1 at the head of a nonloop
edge; a loop has zero incidence. The row at p and the row
normalizing the total edge flow, restricted to p->q and q->p, are

$$\begin{pmatrix}-1&1\\1&1\end{pmatrix},$$

of determinant -2. Total unimodularity therefore fails.

The proposed half-flow is feasible. Suppose it is a proper convex
combination of two feasible nonnegative flows. Every edge outside
its support has zero weight, so nonnegativity makes both flows
zero there. Conservation at p then makes the two remaining
weights equal. Their sum is one, hence both equal one half.
The two feasible flows coincide with the proposed flow, proving
extremality. Intersecting the polytope with further linear
constraints containing this point preserves this argument and
does not make the point integral.

An integral nonnegative flow whose total is one has exactly one
edge of weight one. Conservation forces that edge to be a loop.
Conversely a unit loop flow satisfies every constraint.

A finite partial-function graph has outdegree at most one. Every
weak component contains either one directed cycle with trees
entering it, or a terminal sink with trees entering it. There
cannot be two cycles in one component: following the unique
forward edge would have to branch somewhere on a path between
them. A circulation is zero on every tree edge, by successively
removing leaves. On a directed cycle all edge flows are equal.
Thus the source component has exactly its two-cycle, and its
normalized nonnegative circulation has weight one half on each
edge. Every loop is in another weak component.

For the arithmetic application, L2123 constructs a finite partial
function on the ordinary strip states and identifies its loops
with literal targets. A primitive ordinary source supplies the
two-cycle used here. This is where full ordinary source integrality
enters: a rational boundary path does not supply integer vertices.
The argument does not use the special forcing coefficient one,
and cannot by itself distinguish that coefficient from the
changed-forcing examples with no target.

In particular, a flow modification confined to the source component
cannot produce a target. An arithmetic operation that changes q
and constructs a vertex in another component is not excluded.
The statement concerns the graph formulation, not all possible
changed-value operations.
