---
name: theory/models_computation/pair_trace/L7754_coefficient_area_through_64
desc: "An analytic source cutoff and exact finite enumeration verify the coefficient-area budget through horizon 64."
tags: []
sources: []
id: L7754
statement: |
  For every ordinary positive integer m under the shortcut map, let
  o_u(m) count odd inputs before u and sigma(m) be the first u>=1
  with 3^o_u(m)<2^u, or infinity. For every integer
  1<=H<=min(64,sigma(m)), one has
  3^(sum_{u=0}^{H-1} o_u(m)) <= 2^(H*(H-1)/2)*(m+1)^H.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:41:12Z
updated: 2026-10-27T08:41:12Z
---

# theory/models_computation/pair_trace/L7754_coefficient_area_through_64

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7754_coefficient_area_through_64/_proof|_proof]]: A uniform slope majorant leaves only a finite set of sources and exact integer comparisons.

***

The horizon bound is essential. All positive sources are covered by an analytic
reduction to $1\le m\le352268$ and an exact computation on that finite set.
This does not establish an induction on the horizon.

## Verification

Author-recorded finite computational result, tier 0. The
[proof and reduction](_proof.md) specify the analytic cutoff and enumeration.
Run the full
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|retained evidence entry point]],
including under Python optimization. The check records 1,217,799 eligible
prefixes and 4,011 nontrivial integer comparisons.
No independent review or kernel verification of the reduction is asserted.

## Roadmap

The restricted statement is established at author standing.
[[theory/models_computation/pair_trace/L7753_coefficient_area_budget/_index|L7753 leaves the unbounded arithmetic estimate open]].
