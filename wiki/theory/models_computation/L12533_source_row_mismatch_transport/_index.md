---
name: theory/models_computation/L12533_source_row_mismatch_transport
desc: "Actual rotation and maximal-block row transport can move an exact zero to a strict nonzero residual."
tags: []
sources: []
id: L12533
statement: |
  For a positive-exponent 3x+1 cyclic source with original D=2^A-3^K>0,
  let R_i=2^e_i E_(i+1)-3E_i and H_i=(2^e_i-2^e_(i+1))x_(i+2).
  For every integer row coefficient vector c with sum c_i=0,
  V=sum c_i R_i has even coefficient sum and image zero, and its
  one-position shift has image sum c_i H_i. Both literal masses are
  at most sum |c_i|(3+2^e_i), with support at most 2 supp(c).
  The analogous maximal-block unit rows and their next-block mismatch
  charges obey the identities and costs stated in the proof.
  Common-context balanced transport preserves zeros, but arbitrary
  mismatch transport need not: (1,1,1,2,3), D=13, and the balanced
  mass-58 vector (11,1,-14,17,-15) have original image zero and shifted
  image -2/13. For a one-block word (1^(K-1),e), K>=2, and a balanced
  zero v, the shifted image is (1-2^(e-1))v_(K-1)x_0. If x_0>1,
  it is zero or has magnitude greater than three. This last restriction
  concerns balanced one-shift forms, not all even-sum forms.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:41:19Z
---

# theory/models_computation/L12533_source_row_mismatch_transport

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12533_source_row_mismatch_transport/_proof|_proof]]: Actual rotation and maximal-block row transport can move an exact zero to a strict nonzero residual.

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
