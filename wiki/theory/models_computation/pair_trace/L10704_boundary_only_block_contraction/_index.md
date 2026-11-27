---
name: theory/models_computation/pair_trace/L10704_boundary_only_block_contraction
desc: "Boundary-only common-cut contraction fails for each of the block lengths three, four and six."
tags: []
sources: []
id: L10704
statement: |
  For each k in {3,4,6}, the full positive-source CDF A_n of L10696
  satisfies A_(n+k)(z)<=kappa^k A_n(z) for every n>=0 and
  every 0<z<3*2^n, where kappa=((3/2)^(1/4)+2^(-1/4))/2.
status: refuted
tier: 0
depends_on: [L10696]
created: 2026-10-28T20:15:39Z
updated: 2026-10-28T20:19:00Z
---

# theory/models_computation/pair_trace/L10704_boundary_only_block_contraction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10704_boundary_only_block_contraction/_proof|_proof]]: Boundary-only common-cut contraction fails for each of the block lengths three, four and six.

***

The [argument](_proof.md) refutes each of the three universal block-length
assertions with its own exact witness at a zero completion/birth boundary.
It does not refute every possible block length or a paid interior corrector.

[[theory/models_computation/pair_trace/L10696_positive_source_density_completion/_index|L10696 supplies the complete positive-source law and residue recursion]].

## Standing and verification

Author-recorded, tier 0. No independent review or Lean verification is asserted.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/evidence/_index|The runnable finite evidence]] retains the exact inputs, arithmetic and checked domains.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/_index|The consuming argument]] keeps the same ordinary source, the complete companion law and the remaining all-depth gap. This claim does not settle L529.
