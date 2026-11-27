---
name: theory/models_computation/pair_trace/L10438_old_source_cumulative_domination
desc: "The actual two-step old-source cumulative weight need not be dominated at every center cut."
tags: []
sources: []
id: L10438
statement: |
  Use positive shortcut T, M_n={2,5,...,3*2^n-1}, x_n(m)=T^n(m),
  lambda_n=3^{o_n}/2^n with o_n the odd-input count, and theta_n=x_n/lambda_n.
  For every n>=0 and u>0, let W_n(u)=sum_{m in M_n,theta_n(m)<=u}
  lambda_n(m)^{1/4} and W_n^+(u)=sum_{m in M_n,theta_{n+2}(m)<=u}
  lambda_{n+2}(m)^{1/4}, retaining precisely the old sources M_n.
  Then W_n^+(u)<=W_n(u).
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:43:20Z
---

# theory/models_computation/pair_trace/L10438_old_source_cumulative_domination

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10438_old_source_cumulative_domination/_refutation|_refutation]]: The actual two-step old-source cumulative weight need not be dominated at every center cut.

***

Positive carry does not repair pointwise cumulative domination. The pair-energy and source-time estimates retain integrated cancellation instead.

The [refutation](_refutation.md) gives the argument.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The executable evidence]] distinguishes finite certificates from analytic deductions.

## Roadmap

The stated proposition is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/_index|The consuming argument]] identifies the remaining arithmetic estimate and its tested repair.
