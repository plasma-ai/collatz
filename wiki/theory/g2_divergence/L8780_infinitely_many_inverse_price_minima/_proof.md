---
name: theory/g2_divergence/L8780_infinitely_many_inverse_price_minima/_proof
title: "Infinitely many inverse minima for every fixed proper price: argument"
desc: "Author-recorded argument with literal integer scope, dependency roles and controls."
tags: []
sources: []
created: 2026-10-28T04:07:56Z
updated: 2026-10-28T04:07:56Z
---

# Infinitely many inverse minima for every fixed proper price: argument

***

Use [[theory/g2_divergence/L8774_lossless_odd_spine_graph/_index|L8774's complete functional spine graph]].
The price $J_p(U,D)=2^DU^p$ has finite sublevels for every fixed $p\geq1$.
Every inverse edge ending at depth zero strictly increases it: its core
is at least $2^{E+1}W-1>2^EW$, except at the nonexistent positive vertex
$(1,0)$. Raising to $p\geq1$ gives a price greater than $2^EW^p$.
Thus a cheaper inverse ancestor of a positive-depth root has a cheaper
positive-depth ancestor: delete its terminal block of depth-zero vertices,
along which prices strictly increase.

Compress the forward graph to its positive-depth vertices $H$, skipping
depth-zero vertices. A next positive-depth vertex always exists because
literal halving cannot continue indefinitely at a positive integer.
A depth-$E$ vertex has at least $E$ distinct predecessors in $H$.
Indeed each non-top port $h\geq1$ has depth-zero child core
$R_h=2^{E-h+1}3^hW-1\equiv2\pmod3$. The top child of this child has
$v_3(2R_h-1)\geq1$ and hence positive depth. Its compressed forward edge
goes back to the root through that side port. These predecessors are
distinct because their first forward children are distinct.

Every infinite nonrepeating forward ray in $H$ has infinitely many
vertices of depth at least two. Otherwise every sufficiently late literal
odd run would have length at most one. Successive odd values would obey
$y'\leq(3y+1)/4<y$ for $y>1$, impossible on such a positive ray.

If only finitely many inverse $J_p$ minima existed, strict price descent
would terminate at one of them, by properness. Hence all of $H$ would be
the union of the forward trajectories of these finitely many minima.
A finite union of trajectories in a functional graph has only finitely
many vertices with two incoming edges inside that union: a newly added
trajectory can join a prior trajectory only once before their tails agree,
and a trajectory has at most one cycle-entry vertex. The union cannot be
finite because $H$ is infinite. If infinite, one of its rays contains
infinitely many depth-at-least-two vertices. Each has at least two
predecessors in $H$, which would all lie in the union, a contradiction.

This is a universal inverse obstruction, not an assertion about a
hypothetical H2 minimum. Fixed $J_p$ does not globally equal core-first
lexicographic order: $J_9(1,100)>J_9(5,1)$.

**Controls.** The isolated-odd-step decrease uses $3<4$. It is also
compatible with signed-three cycles, which are not excluded. The analogous
decrease fails for five, where the multiplier is $5/4$. All graph vertices
here are ordinary positive integer spines; a real or ternary ray would
not justify the finite-price or decreasing-integer arguments.
