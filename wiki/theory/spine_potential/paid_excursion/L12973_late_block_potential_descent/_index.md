---
name: theory/spine_potential/paid_excursion/L12973_late_block_potential_descent
title: "L12973: A fixed block potential cannot descend uniformly late"
desc: "A fixed block potential cannot descend uniformly late."
tags: []
sources: []
id: L12973
statement: |
  There exist a real kappa, an integer b>=1 and c>0 such that the following
  holds for every positive original m, every finite native forced-offset
  record as defined in L12971 with all original coefficients at least one,
  and every block index j
  at actual shortcut time s_j>=bit_length(m) with the necessary b+1 complete
  blocks present. Put V_j=(x_(s_j)+1)/2^k_j, a_j=2t_(s_(j+1)),
  D_j=sum_(i<j)(k_(i+1)+1), and
  Psi_j=log_2(V_j)+log_2(a_j)/log_2(3/2)+kappa*D_j.
  Then Psi_(j+b)-Psi_j<=-c.
status: refuted
tier: 0
depends_on: [L12971, L12972]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T08:40:00Z
---

# L12973: A fixed block potential cannot descend uniformly late

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12973_late_block_potential_descent/_refutation|_refutation]]: A fixed block potential cannot descend uniformly late.

***

The [complete author argument](_refutation.md) supports the stated tier 0
standing. There is no independent review or formal verification.

**Dependency roles.** [[theory/spine_potential/paid_excursion/L12971_locked_block_coordinates/_index|L12971 supplies the exact block recurrence]]; [[theory/spine_potential/paid_excursion/L12972_late_finite_offset_tails/_index|L12972 supplies the native finite tail construction]].

## Verification

[[research/spine_potential/paid_excursion/offset_admission/evidence/_index|The exact offset-admission evidence]]
reconstructs the finite witnesses and controls. It awards no independent tier.

## Roadmap

The stated result is closed at author standing. The
[[research/spine_potential/paid_excursion/offset_admission/block_payment|block-payment argument]] retains its scope and
[[research/spine_potential/paid_excursion/offset_admission/_index|the whole-target sketch]] identifies the unpaid source bound.
