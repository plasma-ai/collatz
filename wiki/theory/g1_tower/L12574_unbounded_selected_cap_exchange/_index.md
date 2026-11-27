---
name: theory/g1_tower/L12574_unbounded_selected_cap_exchange
title: Unbounded selected cost of one cap exchange
desc: |
  A complete literal positive-integer family has unbounded one-slot selected distortion even when every head and source value may change.
tags: []
sources: []
id: L12574
statement: |
  For t>=2 let H=2^(2t), b=2^t-1, a=H-1 and let x0 be any ordinary positive realizer of 0^(2t) 11 0^t 1 0 1. Keep C=x0+1 fixed and use contact four. Let mu_old and mu_new be the full selected minima for caps (3,1,0) and (2,1,1), respectively, at rho=2/3. Both minima are finite and mu_new/mu_old >=12b^2/(35+20b), which tends to infinity. Thus there is no source-independent uniform selected factor for this cap exchange. No cofinal actual-H1 estimate with source-dependent constants is refuted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T03:48:27Z
updated: 2026-10-30T03:48:27Z
---

# Unbounded selected cost of one cap exchange

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12574_unbounded_selected_cap_exchange/_proof|_proof]]: A complete literal positive-integer family has unbounded one-slot selected distortion even when every head and source value may change.

[[theory/g1_tower/L12574_unbounded_selected_cap_exchange/finite_cap_block|finite_cap_block]]: Exact full-module source ideals and two-sided selected-price brackets through six cap exchanges.

***

The [proof](_proof.md) bounds every nonzero integral form in the new lattice; it does not freeze a head, a source value, or a coefficient pool. The [complete C28 block](finite_cap_block.md) gives a separate exact finite control with a replenishment saving between costly exchanges.

**Standing.** Author-recorded, tier 0. The argument and exact finite checks have no independent review or formal-verification warrant.

**Area frame.** [[theory/g1_tower/_index|The tower chapter frames the present-dominated depth problem]].

**Research role.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/_index|The integral-block sketch uses this result at its stated scope]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]] gives the shared replay command, retained inputs and limitations.

## Roadmap

The stated result is proved at author standing. It supplies no cofinal actual-H1 selected-price bound.
