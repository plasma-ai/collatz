---
name: theory/models_computation/L10918_native_aggregate_transport_price
title: "Native aggregate transport price"
desc: "The fully primitive three-term local product has a positive fixed-source floor and grows on sublinear interior windows of a hypothetical survivor."
tags: []
sources: []
id: L10918
statement: |
  Let t_0=s,...,t_N be one positive integral native history
  q t_(j+1)=p t_j-d_j with p=243,q=128,d_j in {8,9}.
  For i>=0,h>=1,i+h<=N put u=t_i,v=t_(i+h),E=p^h u-q^h v,
  g=gcd(p^h u,q^h v),A=p^h u/g,D=q^h v/g,F=E/g.
  Write x_* for the full prime-to-6 part of x and Pi=A_*D_*F_*/A.
  Then Pi>=8/(243u). If i>=1 and i+h<N, then
  Pi>115v/(9*72^2*243^(2h)). No nonunit deposit or endpoint is omitted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:23:06Z
---

# Native aggregate transport price

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10918_native_aggregate_transport_price/_proof|_proof]]: The fully primitive three-term local product has a positive fixed-source floor and grows on sublinear interior windows of a hypothetical survivor.

***

The [proof](_proof.md) computes the full primitive content and every
nonunit factor. This is a scoped obstruction to a particular three-term
transport, not an impossibility theorem for all fixed-dimensional or
correlated encodings.

## Roadmap

This price statement is closed at author standing. The
[[research/models_computation/source_sensitive_nonvanishing/transport_prices|transport analysis]] identifies the
remaining long-window and correlated-system cases. The actual native
sourcewise height estimate remains open.

## Verification

Author-recorded, tier 0; no independent examination or Lean proof.
The elementary proof is separate from finite calibration. Run from the
repository root:

```sh
uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py --part transport_prices
```

All8190 short words and three retained histories are checked with full
inverse roots,90458 prefixes and378614 interior windows. The minimum
finite prefix product1/27 at s19 is not an asymptotic height estimate.
