---
name: theory/g2_divergence/L4788_unbounded_balanced_orders
title: "Unbounded balanced orders for a nonrational series"
desc: Every nonrational rational-coefficient series has unbounded approximation orders with two equal row degrees; no coefficient-height or waiting-time bound is supplied.
tags: []
sources: []
id: L4788
statement: |
  Let F be a nonrational formal power series over Q. At each order m>=1, let
  (A,B) be a lower-degree row of a reduced Q[X]-basis of the module
  A=B F modulo X^m, as in L4787. Write ell=max(deg A,deg B) and
  h=ord_X(BF-A). Then h is finite, h>=m, and n=2(h-ell)>=m.
  At order n the two reduced row degrees are both n/2. In particular
  balanced orders are unbounded, and their two basis evaluations are
  independent at every nonzero rational point. No coefficient-height
  bound or bound on the waiting time n-m is asserted.
status: proved
tier: 0
depends_on: ["L4787"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T15:03:48Z
---

# Unbounded balanced orders for a nonrational series

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4788_unbounded_balanced_orders/_proof|_proof]]: Complete author argument with its scope and coefficient costs.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
verification or Lean warrant is claimed. The [proof](_proof.md) establishes
exactly the statement above.

**Dependency roles.** [[theory/g2_divergence/L4787_polynomial_approximation_module/_index|L4787]] supplies the reduced basis, complementary degrees and nonzero evaluation determinant.

**Research role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/_index|The paid auxiliary construction]]
uses this result with its coefficient and coverage obligations still open.

## Roadmap

The stated implication is proved at author standing. It does not provide
a uniform coefficient bound or prove L528.

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/_index|finite exact evidence]] checks the indicated
instances and controls; it is not a verification of an asymptotic supplier.
