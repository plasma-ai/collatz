---
name: theory/models_computation/L12534_complete_window_cycle_decoder
desc: "Adaptive transported windows characterize integral cycle closure and compile every empty residue window with finite literal cost."
tags: []
sources: []
id: L12534
statement: |
  For any positive-exponent 3x+1 word w, not necessarily primitive,
  with D=2^A-3^K>0 and cyclic rational source x, let J_0 be any
  closed bounded positive interval containing x_0, including a singleton.
  Transport J_(r+1)=(3J_r+1)/2^e_r and put R=2^A/3^K.
  Choose integers F_r>=e_r+1 with 2^F_r>3R|J_r|. The residue
  class of x_r modulo 2^F_r intersects J_r in an integer for every
  0<=r<K if and only if x is a positive odd integer cycle.
  Every empty window gives a literal even-sum residual in (0,1),
  support at most four, and the explicit finite mass/height bound
  in the proof, using the actual unit price 3+2^e_h. The unit price
  is five only when an exponent-one edge is available. This decoder
  is not a theorem forcing an empty window on an ordinary source.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:41:19Z
---

# theory/models_computation/L12534_complete_window_cycle_decoder

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12534_complete_window_cycle_decoder/_proof|_proof]]: Adaptive transported windows characterize integral cycle closure and compile every empty residue window with finite literal cost.

***

The [proof](_proof.md) gives the exact statement, derivation and limitations.

**Area frame.** [[theory/models_computation/_index|The computation chapter treats constructions on one complete source]].

## Standing and verification

Author-recorded, tier 0. No independent examination or Lean proof is
claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/source_lattices/evidence/_index|retained executable evidence]] checks the stated finite
subjects, costs and controls. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/source_lattices/_index|source-affine argument]] keeps universal ordinary-source
forcing explicitly open.

## Roadmap

The stated result has no remaining obligation at author standing.
The nonterminal ordinary-cycle exclusion target remains open.
