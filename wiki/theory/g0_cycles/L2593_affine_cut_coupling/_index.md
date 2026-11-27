---
name: theory/g0_cycles/L2593_affine_cut_coupling
desc: 'L2593: two independent coefficient vectors give independent affine cut equations at some cyclic anchor exactly when their actual values are not both zero.'
tags: []
sources: []
id: L2593
statement: >-
  Let K>=2 be an integer, m>=3 and d be odd integers, e_i be
  positive integers, and rational y_i satisfy
  2^e_i*y_(i+1)=m*y_i+d cyclically. Put rho=m^K/2^(sum e_i)
  and assume rho!=1. For a rational coefficient vector c, let
  F_(c,a)(x)=A_(c,a)*x+B_(c,a) be its forward affine form using
  each cyclic vertex once from anchor a, and put f_c=sum c_i*y_i.
  Then (m/2^e_a)*A_(c,a+1)-A_(c,a)=(rho-1)*c_a.
  For linearly independent rational vectors c,z, put
  H_a=A_(c,a)*f_z-A_(z,a)*f_c. Then
  (m/2^e_a)*H_(a+1)-H_a=(rho-1)*(c_a*f_z-z_a*f_c),
  and H_a is the determinant of the two affine coefficient pairs.
  Some H_a is nonzero if and only if f_c and f_z are not both zero.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:42:13Z
updated: 2026-10-27T16:42:13Z
---

# theory/g0_cycles/L2593_affine_cut_coupling

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2593_affine_cut_coupling/_proof|_proof]]: Reanchoring one full cyclic affine sum and taking its two-vector determinant.

***

The [proof](_proof.md) is an exact cyclic affine identity. At a fixed
anchor, two independent affine coefficient pairs yield a nonzero constant
integer combination after clearing rational denominators. Thus two
freely weighted certified equations suffice whenever their affine span
has dimension two. This does not supply such equations uniformly.

**Verification record.** Complete author-recorded proof, tier 0. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/_index|shared
exact evidence]] checks every anchor of four retained pairs, including
the seven finite repair witnesses, and checks the zero-value branch on
literal integer controls. No independent review or formalization is claimed.

**Scope.** The result applies to a selected pool. On an integer source,
all small divisible cuts vanish, so the zero branch is necessary. It
neither proves a nonzero-cut supplier nor classifies nonlinear functionals.

## Roadmap

The identity is proved. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/cut_coupling|weighted
construction]] retains the unresolved nonvanishing and strict-size supplier.
