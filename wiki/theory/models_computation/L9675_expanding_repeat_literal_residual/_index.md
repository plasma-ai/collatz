---
name: theory/models_computation/L9675_expanding_repeat_literal_residual
desc: "A repeated actual expanding block has a positive translated-height residual and an explicit four-coordinate integer compiler."
tags: []
sources: []
id: L9675
statement: |
  On a positive 3x+1 cyclic source with an exponent-one unit u of
  image one and coefficient mass five, suppose an actual block B of
  length h and weight a occurs r>=2 consecutive times. Write P=3^h,
  Q=2^a and Q x_(i+h)=P x_i+C, and put Y=(P-Q)x_i+C. For centered
  alpha=P^(-r) modulo Q^r and beta=(1-alpha P^r)/Q^r, the integer
  vector (P-Q)alpha E_(i+rh)+(P-Q)beta E_i+C(alpha+beta)u has even
  coefficient sum, image Y/Q^r, support at most four and mass at most
  |P-Q|(|alpha|+|beta|)+5|C(alpha+beta)|. Height is at most this mass.
  If P>Q, then Y>0; the cylinder Y<2Q^r gives a literal nonzero
  image below two from this even-sum vector. Every ordinary source obeys
  x_i>=(2Q^r-C)/(P-Q) at such an expanding repeated block.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:08:00Z
updated: 2026-10-29T07:25:35Z
---

# theory/models_computation/L9675_expanding_repeat_literal_residual

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9675_expanding_repeat_literal_residual/_proof|_proof]]: A repeated actual expanding block has a positive translated-height residual and an explicit four-coordinate integer compiler.

***

The [proof](_proof.md) gives the exact conventions, argument and limits.

**Area frame.** [[theory/models_computation/_index|The computation chapter frames literal source constructions and their exact finite counterexamples]].

## Standing and verification

Author-recorded, tier 0. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/evidence/_index|exact replay]]
checks the stated finite witnesses, original-source arithmetic and native
controls. It is an author check, not independent verification or a Lean
proof. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/_index|complete-source selection argument]]
keeps the universal ordinary-source gap explicit.

## Roadmap

The stated result has no remaining mathematical obligation at author
standing. It does not solve the universal residual supplier or L526.
