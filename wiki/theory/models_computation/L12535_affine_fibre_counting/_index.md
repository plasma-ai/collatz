---
name: theory/models_computation/L12535_affine_fibre_counting
desc: "A rank-two source-affine lattice admits exact strict-band and zero-fibre counts with finite canonical literal costs."
tags: []
sources: []
id: L12535
statement: |
  Let finitely many rational affine source charges H_i(m)=a_i m+b_i
  be realized on one fixed complete positive-conductor 3x+1 word,
  with original integer numerators N_i=D H_i(m), and let m lie in
  J=[l,u], l<u. Suppose their affine Z-module has rank two.
  For any positive smooth M=2^s3^t, the distinct affine functions
  F=(sum c_i H_i)/M whose original numerator is 0 modulo M and
  whose two endpoint images have absolute value below one form a
  finite, exactly computable family C. Its exact point-zero subfamily
  has size Z=2 ceil(1/h)-1, where h is the endpoint norm of the
  primitive point-zero lattice direction after division by M.
  The subfamily with original numerator M modulo 2M is an exactly
  computable coset, contains no point zeros, and supplies explicit
  representatives when nonempty. The construction counts affine
  functions once, not their infinitely many coefficient lifts.
  For actual rotation mismatch charges with a zero-charge anchor,
  the canonical lifts have the explicit original and literal cost
  bounds in the proof; the displayed literal bound specializes to M=2.
  All counts are decisions on this fixed source, not a forcing theorem.
status: proved
tier: 0
depends_on: [L12533, L9679]
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:41:19Z
---

# theory/models_computation/L12535_affine_fibre_counting

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12535_affine_fibre_counting/_proof|_proof]]: A rank-two source-affine lattice admits exact strict-band and zero-fibre counts with finite canonical literal costs.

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
