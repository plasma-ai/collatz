---
name: theory/models_computation/pair_trace/L10700_uniform_positive_source_density
desc: "A finite all-depth bound for the anchored positive-source density remains open."
tags: []
sources: []
id: L10700
statement: |
  For the complete positive root law A_n=A_n^(2,3) of L10696,
  there is a finite constant C such that for every integer n>=0
  and every real z>0, A_n(z)<=C z.
status: open
depends_on: [L10696]
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:22:03Z
---

# theory/models_computation/pair_trace/L10700_uniform_positive_source_density

[[theory/models_computation/pair_trace/_index|..]]

***

[[theory/models_computation/pair_trace/L10696_positive_source_density_completion/_index|L10696 defines the law and proves the conditional no-divergence consumer]]. [[theory/models_computation/pair_trace/L10699_finite_depth_complete_density_bounds/_index|L10699 proves only the finite depth domain through fourteen]]. The trial constants are 1/2 for the cumulative norm and 7/10 for its reciprocal-square weak norm. [[theory/models_computation/pair_trace/L10697_anchored_character_cascade/_index|L10697 retains the signed character masks needed for an attempted all-depth estimate]]. A source-dependent bound only at actual query centers would already suffice for the direct consumer; no strict weakening relative to L529 is asserted.

## Standing and verification

Open, without a verification tier. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/evidence/_index|The exact evidence record]] states the checked domains, arithmetic and limitations.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/_index|The consuming argument]] retains the fixed original source and identifies the remaining signed estimate. This claim does not settle L529.
