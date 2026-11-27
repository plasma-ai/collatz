---
name: theory/g2_divergence/L4791_binary_macro_paid_exclusion
title: "Binary macro dictionary and a paid exclusion criterion"
desc: The literal 23/32 dictionary gives divergent bounded-depth pd paths, an exact ordinary-source coset, and exclusion conditional on two integer approximants of norm at most 8^m.
tags: []
sources: []
id: L4791
statement: |
  For an ordinary positive integer orbit of the shortcut Collatz map,
  a parity tape that is an infinite
  concatenation of 1101110 and 1110110 is exactly a literal infinite
  depth-macro path in {23,32}. With z=x+1, epsilon=1 for 23 and 0 for 32,
  128 z_(j+1)=243 z_j+136+36 epsilon_j. Such a path diverges and has
  a depth-3 pd time in every macro. After one actual macro, it is
  equivalent to a positive integer path
  128 y_(j+1)=243 y_j+115 epsilon_j, y_j=106 modulo 115,
  where y_j=(115z_j+136)/36 and y_j=0 or -1 modulo 128.
  Write F_m(X)=sum_(j<m) epsilon_j X^j; balanced order means that
  both reduced row degrees in its approximation module equal m/2.
  No such infinite path can have, at unbounded balanced orders m=2h,
  two independent integer pairs of degree at most h, satisfying
  B_i F_m=A_i modulo X^m and max_i(||A_i||_1,||B_i||_1)<=8^m.
  The existence of these bounded pairs for arbitrary ordinary sources
  is an open additional hypothesis.
status: proved
tier: 0
depends_on: ["L4788", "L4789"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T15:03:48Z
---

# Binary macro dictionary and a paid exclusion criterion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4791_binary_macro_paid_exclusion/_proof|_proof]]: Complete author argument with its scope and coefficient costs.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
verification or Lean warrant is claimed. The [proof](_proof.md) establishes
exactly the statement above.

**Dependency roles.** [[theory/g2_divergence/L4788_unbounded_balanced_orders/_index|L4788]] supplies unbounded balanced orders after rational codes are excluded; [[theory/g2_divergence/L4789_paid_auxiliary_values/_index|L4789]] converts independent small rows into the fixed-source contradiction.

**Research role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/_index|The paid auxiliary construction]]
uses this result with its coefficient and coverage obligations still open.

## Roadmap

The stated implication is proved at author standing. It does not provide
a uniform coefficient bound or prove L528.

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/_index|finite exact evidence]] checks the indicated
instances and controls; it is not a verification of an asymptotic supplier.
