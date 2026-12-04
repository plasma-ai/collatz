---
name: theory/g0_cycles/L7923_attached_literal_component_obstruction/_proof
desc: "A component containing a directed cycle is its basin; attachment preserves that component even when new predecessor vertices are admitted."
tags: []
sources: []
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:40:00Z
---

# theory/g0_cycles/L7923_attached_literal_component_obstruction/_proof

***

In a graph of outdegree at most one, let C be a directed cycle and let
B be the set of vertices whose forward trajectories enter C. Every
vertex in B has its unique successor in B. If an edge enters a vertex
of B, its initial vertex is also in B. Thus every vertex adjacent to
B in the underlying undirected graph belongs to B. Conversely a
forward path from a vertex of B to C is an undirected connection.
Consequently B is precisely the weak component of C, even for an
infinite graph. It has no other directed cycle.

For the component K in the statement, induction on replacements shows
that every inserted vertex remains in K: its stipulated path attaches
it to a retained vertex already in K. All unchanged vertices remain
there as well. Any closed walk in K follows unique successors. Since
it closes, it lies on a directed cycle, whose length divides the walk
length. K's only directed cycle has length 2t. It cannot divide t.

If a new single coordinate is outside K while both neighboring
coordinates are in K, either literal incident edge would give an
undirected connection to K. Both edges must therefore be absent.
This is a statement about that coordinate edit, not about arbitrary
global constructions or the number of defects in other protocols.

For the arithmetic application, use actual forcing-d source values
x_i and low(R)=2^nu_2(R), so that
$$2^{e_i}x_{i+1}=3x_i+d.$$
Set
$$h_i=\sum_{j=0}^{t-1}e_{i+j}-a,\quad
\ell_i=\max(-h_i,0),\quad r_i=\max(h_i,0),$$
$$P_i=2^{\ell_i}x_i,\quad Q_i=2^{r_i}x_{i+t},\quad
\alpha_i=e_i+\ell_i-\ell_{i+1}.$$
The identities of
[[theory/g0_cycles/L2100_coupled_height_decomposition/_index|the coupled normalization]]
give positive t-periodic alpha and exchange P and Q after t.
Their exact valuations are ell and r because the source values are
odd. Hence both rows follow the graph's literal edges.

At a phase with nonzero h, their valuations differ, so P_i and Q_i
are distinct. At a phase with h=0, equality would say x_i=x_(i+t).
Determinism would then contradict the source's primitive period 2t.
Vertices at different phases are distinct by their phase label.
The exchanged traversal is therefore a simple directed 2t-cycle.
The coordinatewise maximum chooses one of its two vertices at every
phase and lies wholly in its weak component. The abstract argument
applies without restricting how far its predecessor trees extend.

Clipping a coordinate or inserting an arbitrary vertex need not preserve
its component and is outside the attachment premise. The proof is also
valid for deterministic phase graphs of other multipliers and forcings;
it makes no distinction between 3x+1 and the cycle-bearing controls.
