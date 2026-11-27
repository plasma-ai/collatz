---
name: theory/spine_potential/paid_excursion/L12974_block_precision_potential_descent
title: "L12974: Block precision does not pay a local potential"
desc: "Block precision does not pay a local potential."
tags: []
sources: []
id: L12974
statement: |
  There exist a fixed real kappa and c>0 such that for every positive
  original m with a finite native forced-offset record as defined in L12971 and all original
  coefficients at least one, every consecutive complete post-even block pair
  satisfying V_0<2^D_j and V_j<2^D_j has Psi_(j+1)-Psi_j<=-c, where
  D_j=sum_(i<j)(k_(i+1)+1), V_j=(x_(s_j)+1)/2^k_j,
  a_j=2t_(s_(j+1)), and
  Psi_j=log_2(V_j)+log_2(a_j)/log_2(3/2)+kappa*D_j.
status: refuted
tier: 0
depends_on: [L12971]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T08:40:00Z
---

# L12974: Block precision does not pay a local potential

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12974_block_precision_potential_descent/_refutation|_refutation]]: Block precision does not pay a local potential.

***

The [complete author argument](_refutation.md) supports the stated tier 0
standing. There is no independent review or formal verification.

**Dependency roles.** [[theory/spine_potential/paid_excursion/L12971_locked_block_coordinates/_index|L12971 supplies the exact block recurrence]].

## Verification

[[research/spine_potential/paid_excursion/offset_admission/evidence/_index|The exact offset-admission evidence]]
reconstructs the finite witnesses and controls. It awards no independent tier.

## Roadmap

The stated result is closed at author standing. The
[[research/spine_potential/paid_excursion/offset_admission/block_payment|block-payment argument]] retains its scope and
[[research/spine_potential/paid_excursion/offset_admission/_index|the whole-target sketch]] identifies the unpaid source bound.
