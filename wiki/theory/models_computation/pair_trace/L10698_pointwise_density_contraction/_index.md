---
name: theory/models_computation/pair_trace/L10698_pointwise_density_contraction
desc: "Pointwise two-step mean contraction fails in the complete root law."
tags: []
sources: []
id: L10698
statement: |
  For the complete positive root cumulative law A_n=A_n^(2,3) of L10696,
  for every integer n>=0 and every real z>0,
  A_(n+2)(z)<=kappa^2 A_n(z).
status: refuted
tier: 0
depends_on: [L10696]
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:22:03Z
---

# theory/models_computation/pair_trace/L10698_pointwise_density_contraction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10698_pointwise_density_contraction/_refutation|_refutation]]: Pointwise two-step mean contraction fails in the complete root law.

***

The [refutation](_refutation.md) gives the complete argument.

[[theory/models_computation/pair_trace/L10696_positive_source_density_completion/_index|L10696 defines the complete original-source law used in the counterexample]].

## Standing and verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/evidence/_index|The exact evidence record]] states the checked domains, arithmetic and limitations.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/_index|The consuming argument]] retains the fixed original source and identifies the remaining signed estimate. This claim does not settle L529.
