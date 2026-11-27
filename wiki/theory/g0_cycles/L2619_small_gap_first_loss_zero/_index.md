---
name: theory/g0_cycles/L2619_small_gap_first_loss_zero
desc: A small maximum rank gap and static unit restrictions do not force the first dyadic loss to be terminal zero.
tags: []
sources: []
id: L2619
statement: |
  Let a be a nonnegative integral vector of length K>=2 and S=sum(a)>0,
  x_j=3+2j+2*sum_(l<=j)a_l. Suppose all x_j are odd nonmultiples of three,
  x_0>=7, the exact odd unit successor of x_0 lies in x, CUT and HEIGHT
  of L2607 hold, and 6*max(a)<=S. Let d_z be the least dyadic d with S<3d.
  If the cyclic-interval quotient pair of L2607 is independent at d=1,
  then it is independent at every dyadic d<d_z.
status: refuted
tier: 0
depends_on: [L2607]
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2619_small_gap_first_loss_zero

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2619_small_gap_first_loss_zero/_refutation|_refutation]]: A small maximum rank gap and static unit restrictions do not force the first dyadic loss to be terminal zero.

***

**Standing.** Author-recorded refutation, tier 0. No independent review or formal verification is claimed.

The [argument](_refutation.md) gives the exact statement, evidence and limitations.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/evidence/_index|Executable evidence]] reconstructs the relevant witnesses using exact arithmetic. It awards no independent tier.

**Dependency roles.** [[theory/g0_cycles/L2607_cyclic_interval_loss_scale/_index|L2607 supplies the cyclic-interval dependence predicate and the static unit CUT and HEIGHT restrictions]].

## Roadmap

The first-loss inference is refuted at the stated static scope. The last-transition characterization remains valid. First-loss exclusion on an actual ordinary cycle is still open and is not needed by the direct profile-dual sketch.
