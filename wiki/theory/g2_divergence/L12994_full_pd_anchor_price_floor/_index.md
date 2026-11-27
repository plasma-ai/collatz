---
name: theory/g2_divergence/L12994_full_pd_anchor_price_floor
title: "Full-pd price floors for plus-one birth rows"
desc: "Adjacent shallow-anchor rows have linear complete price; comparable variable-window rows require a logarithmic separation for fixed power saving."
tags: []
sources: []
id: L12994
statement: |
  On a positive ordinary shortcut-three orbit let P_t=3^(s_t)/2^t,
  d_t=v2(X_t+1), and q_t=(X_t+1)/P_t. Suppose t is full pd, meaning
  3d_(t+j)<=3d_t+2j for all j>=0, with d=d_t>=1. For u=t+d+1,
  write X_t+1=2^d m, m odd, and e=d_u. The complete comparison price
  of q_t and q_u at u equals non6(m)(X_u+1)/2^(e+1) and is at least
  (X_u+1)/2^(1+floor((5d+2)/3)). More generally let u=t+L, L>=d,
  q_t!=q_u, and P_u q_t >= (X_u+1)/2. Then their complete price at u
  satisfies Jstar/(X_u+1)>=2^(-5L/3), and the transported old leading
  is 2^(L-d). Hence Jstar<=C_J X_u^eta, eta<1, requires
  L>=(3/5)((1-eta)log2(X_u)-log2(C_J)), while the leading body
  a<=C_a X_u^(3/2) requires L-d<=(3/2)log2(X_u)+log2(C_a).
  This restricts only these unscaled birth rows and does not exclude
  variable windows, native rescalings, or other paid originals.
status: proved
tier: 0
depends_on: [L12988]
created: 2026-10-30T04:36:36Z
updated: 2026-10-30T04:36:36Z
---

# Full-pd price floors for plus-one birth rows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L12994_full_pd_anchor_price_floor/_proof|_proof]]: The full-pd bound controls the dyadic coordinate of a primitive comparison but leaves logarithmic windows open.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is algebraic and
does not invoke a conjectural orbit or a logarithmic estimate.

**Dependency roles.** [[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988 supplies the complete primitive comparison price used in the statement]].

## How to verify

Read the [proof](_proof.md), including the distinctness and comparability
hypotheses of the variable-window clause. The finite calibration in
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/anchor_and_tail_limits|the anchor and tail analysis]] is ancillary; it does not replace the argument.

## Roadmap

The stated price floors are complete at author standing. Logarithmic windows
remain possible. Acquiring a suitable original from one fixed payment and
forcing its approximation and next-cut transport are separate open inputs.
