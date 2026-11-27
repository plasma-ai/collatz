---
name: theory/g2_divergence/L4904_three_divisible_proper_height_donor
title: A three-divisible source class has a cheaper common-future donor
desc: A literal nine-step donor joins the first forward state while reducing a proper integer source height by a factor greater than 512.
tags: []
sources: []
id: L4904
statement: |
  For the positive shortcut Collatz map, define d(x)=v2(x+1) and
  J(x)=2^d(x)*oddpart(x+1)^9. For every positive n=435 mod 648,
  the integer m=(256n+15)/81 is greater than n, has d(m)=5 while
  d(n)=2, and follows the exact word OOOOOEEEE to T(n).
  Moreover J(m)/J(n)=(2^48/3^36)*((n+3/8)/(n+1))^9<1/512.
  Thus any such n has a strictly cheaper original source with the same
  future, and no minimum-J divergent H2 source lies in this residue class.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:50:00Z
updated: 2026-10-27T10:03:01Z
---

# A three-divisible source class has a cheaper common-future donor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4904_three_divisible_proper_height_donor/_proof|_proof]]: A literal nine-step donor joins the first forward state while reducing a proper integer source height by a factor greater than 512.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
examination, grade or Lean warrant is asserted. The [complete proof](_proof.md)
establishes exactly the statement above.

This includes a class divisible by 3, whose unshifted inverse tree has no odd branches. Joining T(n) avoids that obstruction. Universal minimum-conditioned coverage remains open.

**How to verify.** Read the [proof](_proof.md) and the
[[research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/dictionary|complete original-source dictionary]]. The
[[research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/evidence/_index|shared exact finite evidence]] checks the stated
finite domains and arithmetic witnesses. Its computations do not establish
the infinite conclusions in place of their written proofs.

## Roadmap

The displayed result is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/proper_source_descent|whole-target sketch]] keeps its original-source
coverage and full-depth exit obligations open.
