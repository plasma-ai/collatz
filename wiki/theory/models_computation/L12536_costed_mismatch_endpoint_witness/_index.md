---
name: theory/models_computation/L12536_costed_mismatch_endpoint_witness
desc: "An explicit complete-source mismatch witness has even literal mass 210, height 34 and support eighteen."
tags: []
sources: []
id: L12536
statement: |
  For the fixed complete word at guarded_transfer/evidence/assets/near_critical_word.json,
  K=15601 and A=24727, retain its original D and all source rotations.
  An explicitly retained zero combination of actual unit rows has
  literal mass 288, coefficient sum 6 and support 21. Its shifted
  image divided by two is Phi=(65m-4665007)/509607936, where
  m=x_160 is the actual minimum. On the complete Sigma localization
  interval J defined in the proof, 0<Phi<3593/10^6. The retained
  literal vector representing 1-Phi has even coefficient sum, mass
  210, height 34 and support eighteen. These are costs of this
  witness, not optimal costs or uniform bounds on all words.
status: proved
tier: 0
depends_on: [L12533, L9679]
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:41:19Z
---

# theory/models_computation/L12536_costed_mismatch_endpoint_witness

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12536_costed_mismatch_endpoint_witness/_proof|_proof]]: An explicit complete-source mismatch witness has even literal mass 210, height 34 and support eighteen.

***

The [proof](_proof.md) gives the exact statement, derivation and limitations.

**Area frame.** [[theory/models_computation/_index|The computation chapter treats constructions on one complete source]].

## Standing and verification

Author-recorded, tier 0. No independent examination or Lean proof is
claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/source_lattices/evidence/_index|retained executable evidence]] checks the stated finite
subjects, costs and controls. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/source_lattices/_index|source-affine argument]] keeps universal ordinary-source
forcing explicitly open.

**Dependency roles.** [[theory/models_computation/L12533_source_row_mismatch_transport/_index|L12533 supplies the interface used in the proof]]; [[theory/models_computation/L9679_native_smooth_literal_compiler/_index|L9679 supplies actual-row literal division and unit conversion]].

## Roadmap

The stated result has no remaining obligation at author standing.
The nonterminal ordinary-cycle exclusion target remains open.
