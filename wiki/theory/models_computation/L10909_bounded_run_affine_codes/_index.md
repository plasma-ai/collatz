---
name: theory/models_computation/L10909_bounded_run_affine_codes
title: "Affine block codes on the bounded-run shift"
desc: "Every rational affine source map on the full no-000/no-111 shift is a constant, a shift, or a consecutive triple sum, up to complement."
tags: []
sources: []
id: L10909
statement: |
  Let m>=1, p=243,q=128,R=115,lambda=p/q. Let f map the legal binary m-blocks
  with no 000 or 111 to {0,1}, h be rational-valued on legal (m-1)-blocks,
  and c be rational. If q h(w[1:])-p h(w[:-1])=R(f(w)-c w_0)
  for every legal m-block w, then f is constant, a coordinate projection
  or its complement, or the sum of three consecutive coordinates minus
  one or its complement. Corresponding c are 0, +/-lambda^i and
  +/-lambda^i(1+lambda+lambda^2), respectively. In particular 0<c<1
  is impossible. All listed rules admit such an h, which is unique.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:33Z
---

# Affine block codes on the bounded-run shift

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10909_bounded_run_affine_codes/_proof|_proof]]: Every rational affine source map on the full no-000/no-111 shift is a constant, a shift, or a consecutive triple sum, up to complement.

***

Projection indices range from 0 through m-1; triple starting indices
range from 0 through m-3 and require m>=3.

The hypothesis covers the entire bounded-run shift. It does not assume
that a word comes from an ordinary integer source. Consequently the result
does not exclude a map on a smaller, source-conditioned language.

## Roadmap

The classification is complete at author standing. An unbounded-memory,
nonlinear or genuinely source-conditioned contraction is outside its
scope. [[research/models_computation/source_sensitive_nonvanishing/run_dynamics|The run analysis]]
keeps the native-coordinate denominator incurred by the triple map.

## Verification

Author-recorded, tier 0. No independent examination or Lean proof is claimed. The [complete argument](_proof.md) records its exact scope. The [[research/models_computation/source_sensitive_nonvanishing/evidence/_index|shared evidence]] retains the finite inputs and checks. From the repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite sources at different lengths are not one infinite ordinary source.
