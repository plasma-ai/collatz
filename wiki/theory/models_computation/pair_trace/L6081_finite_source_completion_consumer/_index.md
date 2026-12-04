---
name: theory/models_computation/pair_trace/L6081_finite_source_completion_consumer
desc: "A bounded finite pool of actual donors supplies a completion-minimum contradiction; strict source-minimum separation and a two-donor budget are sufficient inputs."
tags: []
sources: []
id: L6081
statement: |
  For the positive shortcut 3x+1 map let A_t(n)=3^O_t(n)/2^t
  and L_t(n)=T^t(n)/A_t(n), with L(n)=lim_t L_t(n). Suppose n is a global minimum of finite
  completion among divergent positive integers, least integer among ties.
  No fixed finite set S contained in {1,...,n-1} can supply pairs
  (m_j,M_j) with m_j in S, M_j tending to infinity and
  L_(M_j)(m_j)<=L(n). For h>=3 let a_h be the least positive source
  with h blocks from {110,101}, beginning (110)^3, and b_h the least
  positive source with h blocks from {110,101,011}. If n has its entire
  itinerary in {110,101}, then a_h and b_h both eventually equal n.
  Thus b_h<a_h cofinally excludes this minimizing-source case. The same
  case is excluded if min(L_(3h)((n-15)/4),L_(3h)((11n-57)/16))<=n+5
  cofinally. Neither sufficient input is asserted here.
status: proved
tier: 0
depends_on: ["L6000"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T01:44:29Z
---

# theory/models_computation/pair_trace/L6081_finite_source_completion_consumer

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6081_finite_source_completion_consumer/_proof|_proof]]: Monotone real completion, finite-source compactness and shifted close-gap donors prove the conditional consumers.

***

The [proof](_proof.md) fixes the original integer before taking any
limit. Its compactness step uses a finite donor pool bounded independently
of the horizon; unequal output counts and lengths are allowed.

**Dependency roles.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000
supplies finite completion for divergent integers]], which ensures that a
global completion minimum exists if any divergent integer exists.
The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/source_minima/_index|source-minimum construction]] keeps the two sufficient
inputs open and records their finite tests and failed ordering repairs.

## Verification

Author-recorded proof, tier 0. No independent review or formal verification.
The source-minimum packet contains illustrative exact finite tests; those
tests do not supply either cofinal hypothesis.

## Roadmap

The consumer is proved at author standing. Strict source-minimum separation
and the joint two-source completion estimate remain open, as do coverage
of arbitrary divergent words and exclusion of positive nontrivial cycles.
