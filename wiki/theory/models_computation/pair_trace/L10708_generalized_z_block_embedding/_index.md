---
name: theory/models_computation/pair_trace/L10708_generalized_z_block_embedding
desc: "Generalized Z-number bands for 9/8 and 2187/2048 embed into two positive shortcut block families."
tags: []
sources: []
id: L10708
statement: |
  For coprime integers P,Q with 1<P/Q<2, call xi>0 a band realizer if
  0<=fractional_part(xi*(P/Q)^k)<1/Q for every k>=0. A band realizer
  for P/Q=9/8 produces, after a finite initial shift, one divergent
  positive integer shortcut orbit whose blocks are 110 or 101. A band
  realizer for P/Q=2187/2048 similarly produces blocks 11110111000 or
  11110110100. The substitutions are x_k=2 floor(xi*(9/8)^k)-5 and
  x_k=128 floor(xi*(2187/2048)^k)-17, respectively. Thus L529 implies
  emptiness of both band-realizer sets. No reverse implication, emptiness
  assertion, or implication to the original Mahler 3/2 problem is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:47:53Z
updated: 2026-10-28T21:47:53Z
---

# theory/models_computation/pair_trace/L10708_generalized_z_block_embedding

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10708_generalized_z_block_embedding/_proof|_proof]]: A two-digit integer-part recurrence gives the explicit positive shortcut embeddings.

***

[The proof](_proof.md) derives the implication from integer and fractional parts.
It imports no fractional-part spread theorem.

## Standing and verification

Author-recorded, tier 0; no independent review or Lean verification is asserted.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/evidence/_index|Finite block checks]] verify both digit types using changing finite realizers, not infinite band realizers.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/phase_restrictions|The phase-restriction attempt]] explains the remaining variable-product gap. The statement gives precise conditional implications, not a new resolution or a survey of the current status of these band problems.
