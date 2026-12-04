---
name: theory/models_computation/moving_height_blocks/L9747_block_residue_duality/_proof
desc: |
  The original source and endpoint of a native block or cumulative boundary are its two least positive affine-carry residues.
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# theory/models_computation/moving_height_blocks/L9747_block_residue_duality/_proof

***

**Verification record.** Complete author-recorded argument at the stated scope; no external theorem premise or independent review.

For a nonabsorbed block, A exceeds floor(log2 x), so x<2^A. The native
integer companion cap gives 0<z<=d^T-2. For absorption at 1, multiplying the
actual odd-edge ratios gives 2^A=x product(d+c/n)>x; every factor exceeds 1.
Also z=1<d^T because the word is nonempty. Reducing the exact affine identity
modulo 2^A and d^T proves the two residue formulas and their least-positive
representatives. Both multipliers are invertible in their indicated modulus.

For cumulative boundaries the first block gives x<2^A. At a later
nonabsorbed boundary, its final local cap gives n_j<d^t_j<=d^T; at an
absorbed boundary n_j=1<d^T. Keep the last nonempty cumulative word after
absorption, instead of applying a zero-edge local cap. The same reductions
apply. This arithmetic identity holds on the native controls and supplies no
control-separating descent inequality.
