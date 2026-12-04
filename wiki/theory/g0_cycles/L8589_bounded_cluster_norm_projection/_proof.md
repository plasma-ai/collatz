---
name: theory/g0_cycles/L8589_bounded_cluster_norm_projection/_proof
desc: "A vanished same-fixed-point cluster projects strictness to one local event."
tags: []
sources: []
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8589_bounded_cluster_norm_projection/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|the original family, actual normalizers and fixed-recipe event conventions]] and [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the mixed source law]]. All deductions below have author standing. No external theorem is imported.

In the explicit alias of L8588, the scalar in T=((5*2^w-14)/4)*(x_a+1) is a nonzero
dyadic rational, so its norm is a positive integer. Hence

    N(T)>=N(x_a+1).

Strictness of ANY such completion is contained in the same local event
N(x_a+1)<1. The BOD local theorem pays that event at h_a, independently
of the width w, the distant anchor, and every intervening block. Count it
once per local label/template. The small-norm test is for an auxiliary
shifted state; no claim that x_a+1 itself is an original member is needed.
`wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/util/bounded_alias.py` checks this exact norm identity on all 64 completions.
No strict member occurs in this fiber, but absence is not the proof.

A reusable version explains what must be generalized. Suppose two bounded
local affine maps have the same rational fixed point phi. For any integer
form on their four labels whose coefficients sum to zero, rewrite it as

    T=A*(x_a-phi)+B*(x_c-phi),

where A and B are the collapsed cluster coefficients. Both are dyadic
rationals at the actual source. If one vanishes and the other is nonzero,
the surviving scalar has norm at least one. Strictness therefore projects
to N(x-phi)<1. When the local words have fixed bounded length, phi comes
from a fixed finite set. Clear its fixed denominator M, and the projected
integer form M(x-phi) has norm below N(M). L8572's transported local
theorem pays nonconstant nonaligned cases; aligned forms have norm at least
x0, and the fixed constant cases are kept. All-ones local maps have
phi=-1, giving the explicit alias. This lemma is exact; it is not a classification of every
bounded long-arc common root.
