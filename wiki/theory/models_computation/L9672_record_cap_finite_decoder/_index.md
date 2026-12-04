---
name: theory/models_computation/L9672_record_cap_finite_decoder
desc: "Every strict backward record has an explicit height cap and a finite exact integrality decoder."
tags: []
sources: []
id: L9672
statement: |
  Let e be a positive exponent word of length K>=2 and weight A, with
  D=2^A-3^K>0 and positive cyclic source x_i=N_i/D satisfying
  2^(e_i)x_(i+1)=3x_i+1. A strict backward record i satisfies
  2^(sum of the j exponents immediately before i)>3^j for every
  1<=j<K. Every minimum is a record, and every record has
  x_i<U=K*2^A/(3D). At any such record i, let theta be the least power
  2^t with integer t>=0
  of two strictly above U, Nstar=A+ceil(log2 K), and r the least
  nonnegative residue N_i D^(-1) modulo 2^Nstar. Then r<theta if and
  only if x_i is an integer. In that case r=x_i and the whole source
  is integral. Records need not be unique or minimum coordinates.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:08:00Z
updated: 2026-10-29T07:25:35Z
---

# theory/models_computation/L9672_record_cap_finite_decoder

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9672_record_cap_finite_decoder/_proof|_proof]]: Every strict backward record has an explicit height cap and a finite exact integrality decoder.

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
