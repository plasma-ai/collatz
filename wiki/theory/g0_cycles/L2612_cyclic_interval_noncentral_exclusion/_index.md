---
name: theory/g0_cycles/L2612_cyclic_interval_noncentral_exclusion
desc: An ordinary positive-unit cycle cannot have a noncentral dependence of its full cyclic interval residuals.
tags: []
sources: []
id: L2612
statement: |
  Under all the connected ordinary-cycle and residual definitions of L2607,
  there is no integer scale d>=1 at which both W_(2,d), W_(3,d) are nonzero
  and proportional with ratio different from 3/2. Thus every dependence
  is central or has a zero vector. The target cycle exclusion is not asserted.
status: proved
tier: 0
depends_on: [L2606, L2607, L2613]
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2612_cyclic_interval_noncentral_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2612_cyclic_interval_noncentral_exclusion/_proof|_proof]]: An ordinary positive-unit cycle cannot have a noncentral dependence of its full cyclic interval residuals.

***

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

The [argument](_proof.md) gives the exact statement, evidence and limitations.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/evidence/_index|Executable evidence]] reconstructs the relevant witnesses using exact arithmetic. It awards no independent tier.

**Dependency roles.** [[theory/g0_cycles/L2606_joint_rank_residuals/_index|L2606 supplies the noncentral normal forms]]; [[theory/g0_cycles/L2607_cyclic_interval_loss_scale/_index|L2607 supplies the cyclic-interval restrictions and unit cut and height bounds]]; [[theory/g0_cycles/L2613_exponent_pattern_packing/_index|L2613 supplies exact integer pattern packing]].

## Roadmap

The noncentral branch is closed at author standing. Central and terminal-zero cases still require a unit-specific global supplier; this theorem alone does not prove the cycle target.
