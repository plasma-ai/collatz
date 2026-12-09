---
name: theory/g1_tower/L12570_normal_order_replenishment
title: Selected normal-order replenishment
desc: "An exact selected-price recurrence, its unproved acquisition estimate, and the precise limitation of fixed rational pools."
tags: []
sources: []
id: L12570
statement: |
  Let F be an integral formal power series, rho=2/3, and Lambda_m the
  integral quadratic forms with deg P0<=m-1, deg P1,P2<=m-2 and contact
  2m-2, m>=2. Let K_m be its extra-contact kernel and H_(m+1) the image
  of the constant-head map (P1(0),P2(0)) on Lambda_(m+1). There is an
  exact sequence 0 -> K_m --z--> Lambda_(m+1) -> H_(m+1) -> 0.
  For each fixed integer C, the least escaping weighted prices satisfy
  mu_(m+1)=min((2/3)mu_m^+,nu_(m+1)), with infinity for missing classes.
  When finite, an average extra-contact logarithmic acquisition cost below
  one bit per order is sufficient for the Q2-ESC price exponent. This cost
  bound is not asserted. A scheme restricted to scalar recombinations of
  one finite rational polynomial span and common monomial shifts cannot
  escape cofinally if F(2/3)=-C in Q_2.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Selected normal-order replenishment

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12570_normal_order_replenishment/_proof|_proof]]: An exact selected-price recurrence, its unproved acquisition estimate, and the precise limitation of fixed rational pools.

***

The [proof](_proof.md) gives the full statement, argument and scope.

**Standing.** Author-recorded, tier 0. No independent review or formal
verification is claimed. L527 remains open.

**Area frame.** [[theory/g1_tower/_index|The tower chapter supplies the present-dominated depth problem motivating this construction]].

**Research role.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/normal_order_replenishment|The selected-price sketch identifies the actual-H1 estimate left open by these results]].

## Roadmap

The stated selected-price recurrence and fixed-pool limitation are closed at author standing (tier 0; no independent review or Lean formalization). Proving the actual-H1 acquisition estimate identified in [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/normal_order_replenishment|the selected-price sketch]] remains open.
