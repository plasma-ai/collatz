---
name: theory/g1_tower/L3673_proportional_gap_odd_place_factorial
desc: Regularized odd-place source values impose affine congruences with a full-period factorial
  divisor.
tags: []
sources: []
id: L3673
statement: Use the source outputs of L3667, with odd a>=3 and eta=+/-1. Let p be an odd prime
  not dividing a, ell>=1, Q=(2^13/a^10)^ell, N=10ell and C=2^(65ell^2+141ell)/a^(50ell^2+105ell).
  Suppose e_p=v_p(Q-1)>0 and both 1-C and 1-8^ell C are p-adic units. The regularized bank
  rho_p defined in the proof is in Z_p and, for every h>=1 and U in S_h, v_p(c_0(U)+rho_p
  c_1(U)) >= n e_p+v_p(n!), n=floor(h/N). No equality with the dyadic bank and no ordinary
  height or exact local-index formula is asserted.
status: proved
tier: 0
depends_on:
- L3650
- L3667
created: '2026-10-27T19:00:00Z'
updated: 2026-10-27T19:10:06Z
---

# theory/g1_tower/L3673_proportional_gap_odd_place_factorial

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3673_proportional_gap_odd_place_factorial/_proof|_proof]]: Regularized odd-place source values impose affine congruences with a full-period factorial divisor. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the stated scope. No independent review or formal verification is claimed.
The fixed proportional-gap tape remains open.

**Dependency roles.** [[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650 supplies the original-bank clocks]]; [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667 supplies the auxiliary root windows and descent equations]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The source-image evidence reconstructs the exact finite checks and countermodels]].
Its finite successes do not establish a cofinal height or shape bound.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/image_quotient|The actual-image sketch states the remaining index and ordinary-shape obligations]].
