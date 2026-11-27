---
name: theory/g0_cycles/L2309_phase_union_reduction
desc: "All phases of an exponent-one pencil use at most two values per third label; matching signed unit factors admit a pair-gap bound."
tags: []
sources: []
id: "L2309"
statement: "For a positive literal rational 3x+1 source with common denominator d prime to six, an exponent-one edge i,j with x_i>1 has the complete 2:1 common-phase triangle norm family N(T_k(b)), where b is in (x_i,x_j], m=floor(log2(x_k/b)), and T_k=-x_i-1+2^(-m)(x_k+(1-x_i)/2). Each third label has at most two m values. With W_k=2^t(2n_k+d-n_i)-2^(m+1+t)(n_i+d), t=max(0,-m-1), two distinct third labels using the same m and nonzero W of the same sign and equal v2,v3 satisfy |N(T_k)-N(T_l)| >= 2 N(x_k-x_l)."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-27T11:09:00Z
updated: 2026-10-27T11:13:11Z
---

# theory/g0_cycles/L2309_phase_union_reduction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2309_phase_union_reduction/_proof|_proof]]: Literal primitive coefficients, phase endpoints and signed valuation factors give the reduction.

***

For a literal rational $3x+1$ edge $x_j=(3x_i+1)/2$ with $x_i>1$,
the canonical triangles in all common annuli placing $i,j$ at weights
$2:1$ have at most two norm values per third label. The explicit values,
phase intervals and an exact reduction of some norm-gap comparisons are
proved in [[theory/g0_cycles/L2309_phase_union_reduction/_proof|the proof]].

These are algebraic reductions. They do not supply a strict member or a
small distinct-norm gap. Their finite application at 87 specified anchors
belongs to [[theory/g0_cycles/L2308_sparse_source_partial_exclusion/_index|L2308]].
Standing is author-recorded, tier 0.

## Roadmap

The stated claim has no remaining author-proof obligation. The global
selection problems remain open in
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/sparse_sources/remaining_suppliers|the remaining suppliers]].
No independent review or higher verification tier is claimed.
