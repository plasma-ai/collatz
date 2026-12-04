---
name: theory/models_computation/L9679_native_smooth_literal_compiler
desc: "Costed division of native source forms by powers of two and three."
tags: []
sources: []
id: L9679
statement: |
  Let w be a positive exponent word containing 1, with K letters,
  A=sum(w), and original conductor D=2^A-3^K>0. Let a comprise all
  rotations x_j=rho_j/D and maximal-block quotients q_j=(x_j+1)/2^k_j.
  For an integer vector c supported on s coordinates and M=p^t,
  p in {2,3}, t a nonnegative integer, if M divides the original
  numerator D(c.a), the actual
  source rows in the proof construct an integer vector representing
  (c.a)/M, supported on at most 2s+2 coordinates. Its explicit mass
  is bounded by the T2 or T3 expression in the proof, and its height
  is at most that mass. Sequential division by the exact binary and
  ternary levels of a nonzero numerator gives odd coefficient sum.
  Whenever the resulting image I has |I|<1, subtracting it from an
  exponent-one unit yields even coefficient sum, image in (0,2),
  mass at most the odd mass plus five, and support at most the odd
  support plus two. This constructs a selected residual; it does not
  assert existence of a subunit selection for every word.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T10:41:57Z
---

# theory/models_computation/L9679_native_smooth_literal_compiler

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9679_native_smooth_literal_compiler/_proof|_proof]]: Costed division of native source forms by powers of two and three.

***

The [proof](_proof.md) states the conventions, argument and limits.

**Area frame.** [[theory/models_computation/_index|The computation chapter frames exact constructions on one complete source]].

## Standing and verification

Author-recorded, tier 0. No independent examination or Lean proof is
claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/evidence/_index|retained replay]] recomputes the
finite witnesses and checks the stated computational scope. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/_index|affine-band argument]] keeps the ordinary-source
selection gap explicit.

## Roadmap

The stated result has no remaining obligation at author standing.
Universal exclusion of nonterminal ordinary cycles remains open.
