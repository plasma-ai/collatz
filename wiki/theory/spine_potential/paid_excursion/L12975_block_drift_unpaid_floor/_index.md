---
name: theory/spine_potential/paid_excursion/L12975_block_drift_unpaid_floor
title: "L12975: Exact block drift and its unpaid source floor"
desc: "Exact block drift and its unpaid source floor."
tags: []
sources: []
id: L12975
statement: |
  On every positive native forced-offset block record as defined in L12971, let
  alpha=log_2(3/2), beta=log_2(3), W_j=x_(s_j)+1=2^k_j*V_j,
  n_j=s_j-s_0, and Phi_j=log_2(W_j)-alpha*n_j. Then
  Phi_(j+1)-Phi_j=-beta+log_2(1+1/(3^k_j*V_j))<=log_2(82/243)<0.
  Writing y_0=W_0+t_(s_0), the exact endpoint identity is
  Phi_j=log_2(y_0)-beta*j+log_2(W_j/(W_j+t_(s_j))),
  with the last term in(-log_2(5/4),0). Therefore a finite source-only lower
  floor for this Phi, with the original and initial block fixed, is equivalent,
  up to these bounded endpoint terms, to
  a finite bound on the number of admitted blocks from that original.
status: proved
tier: 0
depends_on: [L12971]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T08:40:00Z
---

# L12975: Exact block drift and its unpaid source floor

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12975_block_drift_unpaid_floor/_proof|_proof]]: Exact block drift and its unpaid source floor.

***

The [complete author argument](_proof.md) supports the stated tier 0
standing. There is no independent review or formal verification.

**Dependency roles.** [[theory/spine_potential/paid_excursion/L12971_locked_block_coordinates/_index|L12971 supplies the exact block recurrence]].

## Verification

[[research/spine_potential/paid_excursion/offset_admission/evidence/_index|The exact offset-admission evidence]]
reconstructs the finite witnesses and controls. It awards no independent tier.

## Roadmap

The stated result is closed at author standing. The
[[research/spine_potential/paid_excursion/offset_admission/block_payment|block-payment argument]] retains its scope and
[[research/spine_potential/paid_excursion/offset_admission/_index|the whole-target sketch]] identifies the unpaid source bound.
