---
name: theory/models_computation/L11170_native_correction_filters
title: "Exact filters of native odd-step corrections"
desc: "Actual shortcut endpoints give homogeneous moment filters with complete prices; periodic control paths force their values to zero."
tags: []
sources: []
id: L11170
statement: |
  Let a,c be odd integers and let x_0,...,x_(T+L) be positive integers
  following x_next=x/2 for even x and x_next=(a x+c)/2 for odd x.
  Fix d>=1, T>=0,L>=1, and put
  F_(d,i)=(x_i mod 2)((a x_i+c)^d-x_i^d).
  If integer gamma supported on 0,...,T has
  sum gamma_i F_(d,i+j)=C_d independent of 0<=j<L, then
  N_(d,j)=(2^d-1)sum gamma_i x_(i+j)^d-C_d satisfies
  2^d N_(d,j+1)=N_(d,j) for 0<=j<L, 2^(dL)|N_(d,0), and
  |N_(d,0)|<=sum |gamma_i| |(2^d-1)x_i^d-F_(d,i)|.
  If the segment comes from a periodic positive orbit of period P<=L,
  then N_(d,0)=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:09:42Z
updated: 2026-10-29T03:09:42Z
---

# Exact filters of native odd-step corrections

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11170_native_correction_filters/_proof|_proof]]: Exact endpoint algebra preserves all coefficients and explains vanishing on the native control cycles.

***

The full odd-step correction stays inside the coefficient matrix. No
multiplier, switch or nonunit endpoint is dropped. The result applies to the
positive ternary shortcut and to the signed and quinary controls.

The [proof](_proof.md) gives propagation, the primitive original-source
linear form at d=1 and the reason periodic paths yield zero. The
[[research/models_computation/source_jet_filters/_index|source-filter
argument]] explains why a useful affordable direction remains missing.

## Roadmap

The endpoint-preserving identity is proved. A height estimate uniform in
switches and term count, and a nonzero source value on the required scales,
remain open. This is not a divergence or cycle exclusion.

**Verification.** Author-recorded, tier 0. The shared
[[research/models_computation/source_jet_filters/evidence/_index|finite
evidence]] replays sources27 and871 and the3x-1 cycles at5,17 and5x+1
cycles at13,17. No independent examination or Lean proof is claimed.
