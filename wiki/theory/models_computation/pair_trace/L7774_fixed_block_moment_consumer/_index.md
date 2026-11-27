---
name: theory/models_computation/pair_trace/L7774_fixed_block_moment_consumer
desc: "Bounded subsequences of fixed-source coefficient moments are equivalent to no divergence; one sufficiently small moment certifies repetition of every source in the block."
tags: []
sources: []
id: L7774
statement: |
  For positive shortcut Collatz, extend T to zero, put s=1/4,
  lambda_t(m)=3^{o_t(m)}/2^t, where o_t counts odd inputs in the first t
  iterates, and A_j(t)=sum_(0<=m<2^j)lambda_t(m)^s, for integer t>=0.
  Subject to L6000 at its recorded standing, each of the following all-j
  statements is equivalent to L529: for every j>=1, liminf_t A_j(t)<infinity;
  for every j>=1, sum_t A_j(t)<infinity; and for every j>=1 there exist
  0<C_j<infinity and 0<r_j<1 with A_j(t)<=C_j*2^j*r_j^t for all t>=0.
  Put C0=8/(3*(1-2^(-1/40))) and epsilon_j=exp(-s*C0)*(2^j-1)^(-s).
  If A_j(t)<epsilon_j at one horizon, every positive source m<2^j has
  repeated by that horizon. Existence of such a horizon for every j is
  also equivalent to L529. No bound on A_j is supplied. Requiring the
  specific rate kappa=((3/2)^s+2^(-s))/2, even with block-dependent constants,
  additionally excludes every nontrivial positive cycle.
status: proved
tier: 0
depends_on: [L6000]
created: 2026-10-27T20:10:53Z
updated: 2026-10-27T20:10:53Z
---

# theory/models_computation/pair_trace/L7774_fixed_block_moment_consumer

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7774_fixed_block_moment_consumer/_proof|_proof]]: A distinct-prefix carry bound gives the fixed-block moment equivalences and a finite absorption threshold.

***

**Dependency role.**
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the logarithmic carry on distinct ordinary prefixes]].
Its author-recorded qualification is inherited. The equivalence concerns
[[theory/spine_potential/L529_no_divergent_orbit/_index|absence of divergence]],
without assuming that the known positive cycle is the only one.

The [proof](_proof.md) separates the consumer from
[[theory/models_computation/pair_trace/L7777_fixed_source_moment_supplier/_index|the missing moment supplier]].
The [[research/spine_potential/fixed_source_phase_discrepancy/ordered_sampling|sampling argument]]
uses this consumer to remove a separate heuristic absorption step.

## Verification

Author-recorded, tier 0. This is a conditional analytic deduction from L6000,
not independent verification of that premise or a proof of L529.
The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|shared sampling replay]]
checks the short rational comparisons and
the declared finite orbit witnesses; the equivalences are proved in prose.

## Roadmap

The consumer is closed at the stated standing. Supply a fixed-source
bounded subsequence; no exact fair rate or uniform source constant is needed.
