---
name: theory/g1_tower/L3433_sparse_bit_bank_irrationality
desc: |
  Variable Padé windows transport affine-bank irrationality across sparse
  depth-bit changes, with an explicit sufficient support-gap ratio.
tags: []
sources: []
id: L3433
statement: |
  Let b_0=0 and b_j in {0,1}, d_j=4j+5+b_j, and g_j=1. Put
  S_0=T_0=0, S_(j+1)=S_j+d_j, T_(j+1)=T_j+1+d_(j+1), and
  rho=-sum_(j>=0) 2^T_j/3^S_(j+1) in Q_2. Suppose the support
  {j>=1:b_j=1} is infinite and has infinitely many consecutive elements
  p<p' with p'/p>=21/8. Then rho is irrational. The support-gap
  condition is sufficient, not asserted necessary for this approximation
  family or for irrationality. [map: shortcut T]
status: proved
tier: 0
depends_on: [L3432]
created: 2026-10-26T15:40:00Z
updated: 2026-12-04T00:21:21Z
---

# theory/g1_tower/L3433_sparse_bit_bank_irrationality

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3433_sparse_bit_bank_irrationality/_proof|_proof]]: General Gaussian cancellation, exact finite-change transport, and a
quadratic precision gain at support gaps of ratio at least 21/8.

***

**Standing.** Author-recorded proof. This excludes the stated sparse
perturbations of the affine tape, not the determinant-defined binary tape
or arbitrary H1 tapes. It makes no claim of priority or of independent
review.

**Depends on.** The Gaussian-polynomial construction of
[[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|L3432]]
supplies the cancellation identity. The proof below derives its variable
window exponents and the finite-change transport explicitly.

The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/_index|short-coset route]]
uses the result as a calibrated arithmetic input. Its remaining task is
still the positive-integer-bank exclusion for arbitrary H1 tapes.

**How to verify.** Read the self-contained algebra in
[_proof.md](_proof.md), including the strict quadratic comparison and the
nonzero error. The proof has no finite-computation premise.

## Roadmap

The stated sparse-support result has no remaining proof obligation at
author scope. The linked short-coset route still needs arithmetic for
diffuse perturbations and arbitrary H1 tapes; neither follows from this
support-gap condition.
