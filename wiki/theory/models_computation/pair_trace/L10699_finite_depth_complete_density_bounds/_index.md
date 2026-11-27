---
name: theory/models_computation/pair_trace/L10699_finite_depth_complete_density_bounds
desc: "Both ordered density bounds hold at every positive scale through depth fourteen, with all companion tails included."
tags: []
sources: []
id: L10699
statement: |
  For the complete positive root laws A_n,F_n of L10696, for every
  integer 0<=n<=14 and every real z>0,
  A_n(z)<=z/2 and z F_n(z)<=7/10.
  The second sum includes all ordinary positive j=2 mod3.
status: proved
tier: 0
depends_on: [L10696]
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:22:03Z
---

# theory/models_computation/pair_trace/L10699_finite_depth_complete_density_bounds

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10699_finite_depth_complete_density_bounds/_proof|_proof]]: Both ordered density bounds hold at every positive scale through depth fourteen, with all companion tails included.

***

The [proof](_proof.md) gives the complete argument.

[[theory/models_computation/pair_trace/L10696_positive_source_density_completion/_index|L10696 supplies periodic completion, the integral kernel and its signed-error recurrence]].

## Standing and verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/evidence/_index|The exact evidence record]] states the checked domains, arithmetic and limitations.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/_index|The consuming argument]] retains the fixed original source and identifies the remaining signed estimate. This claim does not settle L529.
