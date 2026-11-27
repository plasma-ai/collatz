---
name: theory/g1_tower/L12579_positive_cone_normal_updates
title: Positive cone normal-order updates
desc: |
  A fixed positive point-image cone selects every positive source and obeys the complete normal-order recurrence, but is stricter than source selection.
tags: []
sources: []
id: L12579
statement: |
  For every integer series F and m>=2, use the native integral quadratic lattice Lambda_m and full weighted norm at rho=2/3. Let Q_+ be the cone of nonzero point polynomials a0+a1 X+a2 X^2 with a0>=0, a1<=0 and a2>=0. Every integral form A whose point polynomial A(rho,X) lies in Q_+ has A(rho,-C)>0 for every real C>0, bounded above by max(1,C^2)||A||_w. With the native cone minima mu_m^Q, mu_m^{Q,+} and nu_(m+1)^Q defined in the proof, including infinity for empty classes, mu_(m+1)^Q=min(rho mu_m^{Q,+},nu_(m+1)^Q). If F has nonnegative coefficients, the half-prefix square has point polynomial in Q_+ before cap rebalancing. Cone selection is strictly stronger than ordinary source selection at a finite order: for the ordinary source x0=4098, C=4099 and m=4, the native Q_+ class is empty but the native form (1-2z)X-1 has norm 10/3 and I_4=9*2^12!=0.
status: proved
tier: 0
depends_on: [L12570]
created: 2026-10-30T04:44:00Z
updated: 2026-10-30T04:57:11Z
---

# Positive cone normal-order updates

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12579_positive_cone_normal_updates/_proof|_proof]]: Positivity, the exact restricted recurrence, the positive seed, and an ordinary finite-source counterexample to pointwise equivalence.

***

The [proof](_proof.md) supplies a fixed sign condition for nonvanishing and
restricts the exact normal-order partition to it. It does not bound the
resulting integer minima. The finite counterexample prevents replacing
ordinary source selection by cone selection as a pointwise equivalence.

**Dependency role.** [[theory/g1_tower/L12570_normal_order_replenishment/_index|The complete normal-order sequence]] supplies the zero-head identification and exact norm scaling used by the recurrence.

**Standing.** Proved at author standing, tier 0. No independent review or
proof of L527 is claimed.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/positive_cones|The positive-cone block construction]] retains the full finite prices and the open cofinal estimate. Its [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|shared evidence]] checks the finite counterexample and complete block witnesses.

## Roadmap

The exact statement has no remaining obligations. The cofinal cone acquisition
and integer lift price remain open on the linked research page.
