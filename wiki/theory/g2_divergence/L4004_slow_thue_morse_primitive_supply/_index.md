---
name: theory/g2_divergence/L4004_slow_thue_morse_primitive_supply
title: Growing-period supply on a slow Thue-Morse depth tape
desc: |
  Growing repeated blocks in the specified slow Thue-Morse tape pay the entire original prefix even before primitive division.
tags: []
sources: []
id: L4004
statement: |
  At stage j put D=8+floor(sqrt(j)), take depth order (D,D+1,D+2,D+3)
  or (D,D+2,D+1,D+3) according to even or odd binary digit-sum parity
  of j, append (110)^(D+1), and append the largest e congruent to 2
  modulo 6 for which the complete stage multiplier is at least 4/3.
  This formal DIV*/H2 tape has an irrational two-adic seed. For m=2^n,
  n>=2, the period starting at j=m^2+m/2 with k=m/2 stages has exact
  first-mismatch precision t_(j+2k)+2(m+8)+2; even its raw original-seed
  surplus tends to infinity, with the explicit quadratic lower bound in
  the proof. Hence its full primitive forms give a nonzero supplier.
status: proved
tier: 0
depends_on: [L4000, L4001, L1019]
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:23:42Z
---

# Growing-period supply on a slow Thue-Morse depth tape

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4004_slow_thue_morse_primitive_supply/_proof|_proof]]: Complete author-recorded proof of L4004, with its precise scope.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No
independent examination or Lean warrant is claimed. L528 remains open.

The order selector is fixed. The same conclusion for arbitrary choices of the middle-depth order is not asserted.

The [proof](_proof.md) states all conventions and deductions. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|shared evidence checks the exact witnesses and declared finite reductions]].
Its finite trajectory tests are not an asymptotic theorem.

**Dependency roles.**

- [[theory/g2_divergence/L4000_complete_seed_pullback/_index|L4000]] supplies the original-prefix height identity.
- [[theory/g2_divergence/L4001_distinct_depth_primitive_supply/_index|L4001]] supplies only the minimum-depth affine-deposit estimate.
- [[theory/g2_divergence/L1019_original_seed_periodic_certificates/_index|L1019]] supplies exact mismatch valuation at the common seed.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/_index|remaining content-to-occurrence problem]] asks for
coverage of one fixed positive integer history, beyond the specified forms
and formal tape classes.
