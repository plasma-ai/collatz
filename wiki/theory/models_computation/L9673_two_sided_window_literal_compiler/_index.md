---
name: theory/models_computation/L9673_two_sided_window_literal_compiler
desc: "Actual forward and backward source windows compile one mixed residue into an even literal residual with explicit cost."
tags: []
sources: []
id: L9673
statement: |
  On a positive 3x+1 cyclic source with an exponent-one edge h, put
  u=-3E_h+2E_(h+1), of image one. At coordinate i use actual windows
  2^E x_(i+f)=3^f x_i+c_f and 3^b x_(i-b)=2^H x_i-c_b, with f,b>=0.
  Put M=2^E3^b and let the odd r in [1,2M) solve
  r=(2^E-c_f)3^(-f) modulo 2^(E+1) and r=c_b2^(-H) modulo 3^b.
  The formulas in the proof construct an integer vector v of even
  coefficient sum with v.x=(x_i-r)/M, support at most five and explicit
  finite mass and height. If 0<L<=x_i<theta<=2M and either r<L or
  r>=theta, then 0<|v.x|<2. If x_i is an ordinary integer below
  theta<=2M, then this same vector has image exactly zero.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:08:00Z
updated: 2026-10-29T07:25:35Z
---

# theory/models_computation/L9673_two_sided_window_literal_compiler

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9673_two_sided_window_literal_compiler/_proof|_proof]]: Actual forward and backward source windows compile one mixed residue into an even literal residual with explicit cost.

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
