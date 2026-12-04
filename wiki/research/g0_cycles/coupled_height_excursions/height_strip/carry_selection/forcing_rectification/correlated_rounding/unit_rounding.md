---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/unit_rounding
desc: "Full cyclic binary rounding and adjacent-strip collapse, with unit counterexamples to monotone descent and separate edge feasibility."
tags: []
sources: []
created: 2026-10-28T07:38:31Z
updated: 2026-10-28T07:38:31Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/unit_rounding

***

The [[theory/g0_cycles/L7926_cyclic_binary_rounding_criterion/_index|binary-rounding criterion]]
turns nearest-integer correction of a nonintegral cyclic root into a product
of exact two-state edge matrices. It can change the forcing powers while
retaining ordinary adjacency and full closure. It does not infer simultaneous
compatibility from separately satisfiable phase edges.

The proof also gives a local forcing-size obstruction. If
$d\ge\max_i(2^{\alpha_i}+3)$, no nonintegral root has an ordinary literal
target in its floor/ceiling cube. All retained native source-maximum roots,
including the $125/251$ mirrors, satisfy this bound. Their failed nearest-cube
tests are therefore not evidence against a unit-only existence claim.
At unit forcing the root $(46,53,49)/37$ for
$\alpha=(2,2,2)$ and $q=(1,0,0)$ does round cyclically to $(1,1,1)$
or $(2,2,2)$. This verifies the operation but lies outside the supplier:
$a=2t$ and the normalized cycle is trivial.

Two proposed shortcuts fail even at unit forcing.
[[theory/g0_cycles/L7927_unit_supersolution_descent/_index|A componentwise minimal positive supersolution can retain a nonzero defect]].
For $\alpha=(2,1,2)$, $C=(12,9,15)$, the least one is $(9,7,11)$
with defect $(0,0,2)$. The root of its height vector is $(29,23,37)/5$;
none of its eight nearest integer rows is even a supersolution.
Also [[theory/g0_cycles/L7928_local_binary_edge_completion/_index|every phase edge can be feasible while cyclic completion fails]],
at $q=(1,0,1)$ with root $(46,37,58)/5$. These are exact source-free
unit controls. Neither supplies the two modes of one closed ordinary unit
source.

There is a positive local consumer:
[[theory/g0_cycles/L7925_adjacent_unit_strip_collapse/_index|a cyclic total strip of adjacent positive integers contains a literal unit periodic row]].
Its proof classifies total adjacent edges. A reversing edge forces the next
lower endpoint to be $3\bmod4$, where no total outgoing adjacent edge is
possible. All edges in a cyclic total strip are therefore order-preserving
or coalescing, and the resulting two-point map has a fixed point.

For $a<2t$ such a strip must have a merger. The unit merger is the actual
pair $(4u,4u+1)$, $u$ odd, whose two literal numerators equal $12u+4$.
It could erase the exchanged mode in a newly constructed strip. This is a
sufficient construction condition, not a demonstrated rectification of the
source's own vertices. A total strip has canonical height range at most $2$;
no completeness claim for that class is made. Partial binary edge matrices
and the full correlated graph remain outside this restriction.

For positive general forcing, an adjacent merger requires $d\mid3$ and
so is absent at every retained native forcing. This is a local distinction
only. The $3x-1$ map has the adjacent merger $(3,4)\mapsto(2,2)$ at
$\alpha=2$, while $5x+1$ has none because $2^k-1=5$ has no positive
integer solution. The negative $3x+1$ cycles and the specified positive
$3x-1$ and $5x+1$ controls lack the original odd-half/even-total antecedent.
Their absence from that domain proves no global unit distinction.

The open link is source-conditioned existence: the actual ordinary unit
$S,U$ must force a cyclic binary assignment, a total adjacent strip, or an
accepted branch in the broader graph. Local unit identities and exact
consumers leave this implication unproved. Finiteness, separate edge
feasibility, a one-mode source or monotone defect reduction do not fill it.
