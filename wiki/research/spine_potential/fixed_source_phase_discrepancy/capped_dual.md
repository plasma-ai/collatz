---
name: research/spine_potential/fixed_source_phase_discrepancy/capped_dual
desc: "The full support norm needs arbitrary ordered weights; an exact source-27 witness defeats reduction to contiguous interval indicators."
tags: []
sources: []
created: 2026-10-27T17:02:00Z
updated: 2026-10-27T17:02:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/capped_dual

***

For the fixed bank and cap in
[[theory/models_computation/pair_trace/L7762_joint_root_block_abel_bound/_index|L7762]],
the complete finite dual is $g(y)\le MD(y)$ for every nonnegative
weight vector, with $D$ explicitly defined in
[[theory/models_computation/pair_trace/L7767_interval_dual_obstruction/_index|L7767]].
It preserves signed feature increments before taking each positive part.

On source 27 through horizon 55, all 91 contiguous intervals of the
thirteen aligned four-step blocks pass cap $M=3$. The weighting

$$
y_4=y_8=2,\qquad
y_{12}=y_{16}=y_{20}=y_{24}=y_{28}=y_{32}=3,
$$

with all other weights zero has $g(y)-3D(y)>13/25$.
The omitted endpoint factor at time 48 has zero signed inventory in
this witness; adding only that factor cannot repair it.
These statements are reconstructed by the exact
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|evidence]].

The failed step is the proposed passage from interval dual tests to
arbitrary nonnegative weights. Its missing comparison is **false** for
this norm. A layer-cake decomposition gives the inequality in the
wrong direction, since the combined support price can be smaller
than the sum of the pieces' prices.
This does not refute a larger bank, a stronger interval test, or a
different source-dependent norm.

The repair is to pay the source instead of uniformly capping every
coefficient. The
[[research/spine_potential/fixed_source_phase_discrepancy/paid_corrector|paid dual]]
retains arbitrary weights and their complete endpoint inventories.
Globally bounded binary features add two-sided inventory constraints
and exclude a former signed witness. The remaining task is an actual
arithmetic bound for all feasible weighted inventories.

A separate completeness hazard remains. If two live aligned endpoints
have the same odd core, increasing $k$ and a coefficient gain exceeding
the allowed clock, every polynomial feature cancels and the
nonnegative $b\,k\log2$ term cannot help. Such an endpoint pair would
refute that particular feature class. A same-core return with the
wrong alignment or insufficient gain is not such a counterexample.
No qualifying ordinary-source witness is established here.
