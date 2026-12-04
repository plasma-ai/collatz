---
name: theory/models_computation/L9658_signed_cut_transfer
desc: "Weighted cut identities and winding costs hold, but a small norm need not have a cheap single cut."
tags: []
sources: []
id: L9658
statement: |
  For a complete positive rational 3x+1 source with D=2^A-3^K>0,
  let F=sum u_i x_i be nonzero with integer u_i. Express each x_i
  along the forward path of length less than K from anchor a and write
  F=h_a x_a+c_a. Set z_a=h_a x_a, r_a=3x_a/(3x_a+1),
  lambda=3^K/2^A, epsilon=1-lambda, w_a=1-r_(a-1), and W=sum w_a.
  Then sum w_a z_a=epsilon F, epsilon<=W, and
  min_a(|z_a|+|F-z_a|)<=max(|F|,2 epsilon T-|F|),
  where T=max(0,max_a sign(F)u_a x_a). Nevertheless the primitive
  word (1,1,2,2,2), with F=-166x_0+109x_1=1/13, has no cut with
  z_a(F-z_a)>=0 and every single-cut cost exceeds one.
  If any literal source form F has nonzero {2,3} norm below one,
  full-cycle winding of any dyadically cleared affine cut produces a
  crude affine certificate at an explicit finite winding count and coefficient
  cost. This last assertion assumes the small norm; it does not supply it.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:15:00Z
updated: 2026-10-28T17:31:56Z
---

# theory/models_computation/L9658_signed_cut_transfer

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9658_signed_cut_transfer/_proof|_proof]]: Exact cut recurrences, positive weights, jump bounds, winding costs and their failure to force a norm.

***

The [proof](_proof.md) gives the weighted identities, the jump estimate,
the exact counterexample, and the finite cost of the conditional winding
repair. Constants introduced by quotient coordinates are retained.

## Standing and verification

Author-recorded, tier 0. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/_index|exact replay]] checks the counterexamples,
1268 signed-form jump tests, winding identities and native controls.
The unbounded assertions require the written proof; no independent
verification is claimed.

## Roadmap

An interior weighted average does not force an individual cut into the
desired interval. Winding repairs this only after a norm certificate has
been selected. That selection remains a gap in the
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/_index|whole-source residual sketch]].
