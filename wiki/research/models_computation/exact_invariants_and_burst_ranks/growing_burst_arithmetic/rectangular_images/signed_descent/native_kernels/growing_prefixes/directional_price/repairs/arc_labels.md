---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/arc_labels
title: "The branch label in the two-component arc system"
desc: "An exact rational counterexample to folding the GE components into one autonomous coordinate."
tags: []
sources: []
created: 2026-10-28T20:54:43Z
updated: 2026-10-28T20:54:43Z
---

# The branch label in the two-component arc system

***

[[theory/models_computation/growing_burst_arithmetic/L8205_binary_arc_dictionary/_index|The exact GE signed-arc dictionary]] uses

    s=106/115, w=13/(115*243),
    I_0=(s,s+w), I_1=(s+1/115-w,s+1/115).

The full integer lift satisfies qh_next-ph=106+2epsilon-epsilon_next. A connected-interval decoupling requiring q times the hull width at most one does not apply: the hull width is1/115 and q=128. Total disconnected length cannot be substituted for that width.

Fold by v=q({xi}-s)-epsilon. The exact update is

    v_next=(p/q)v+(p/q-2)epsilon.

It retains the component label. The two folded intervals overlap by169/27945, and forgetting the label is false even on exactly legal one-step lifts. Both following states have v=13/230:

| epsilon | epsilon_next | h | h_next | xi | v_next |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | 77 | 147 | 2294029/29440 | 3159/29440 |
| 1 | 0 | 28 | 54 | 851699/29440 | 169/29440 |

The exact replay checks both strict interval memberships, both integer lifts and the unequal successors. These are one-step states, not infinite integer paths.

Keeping the label repairs the identity. In the tail coordinate phi=C r^j-y_j it becomes phi_next=r phi-(r-1)epsilon, with epsilon=0 allowed when phi<1/r and epsilon=1 when phi>(r-1)/r. Since1<r<2 these domains overlap. The inverse contractions cover[0,1], so arbitrary finite binary real shadows remain possible. A stopping theorem must synchronize that real itinerary with the whole integer congruence indefinitely.

The label-free folding claim is false. A global source-dependent incompatibility theorem for the retained skew product is unknown. Neither a finite transition graph, disconnected total width, nor restoration of the label supplies it. No general prohibition on source-sensitive arc methods is inferred.
