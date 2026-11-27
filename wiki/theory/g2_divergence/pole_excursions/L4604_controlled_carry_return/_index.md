---
name: theory/g2_divergence/pole_excursions/L4604_controlled_carry_return
title: "Every integral carry at slope 17/32 has a controlled pole return"
desc: "Every integral carry at slope 17/32 has a controlled pole return."
tags: []
sources: []
id: L4604
statement: |
  For T, represent an affine state by integers (d,B) through
  phi_(d,B)(x)=(17*3^max(d,0)*x+B)/(32*3^max(-d,0)).
  Every state (0,B), B an arbitrary integer, has a finite equal-length,
  equal-weight paired word identity returning to P=phi_(0,-15).
  One explicit construction uses a complete length-10 contraction cover
  of B modulo 1024, with word weight at most 6 and intercept numerator
  of absolute value at most 328631, followed by the two displayed escapes.
  The interval [-1115,1115] is invariant under its policy and every one
  of its 2231 integers reaches 0 or -4 in at most 11 policy steps.
  Every resulting finite identity has arbitrarily large positive ordinary
  realizers with its actual terminal binary guard. This controls word
  cylinders; it does not force returns on an already fixed source.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:36:42Z
updated: 2026-10-26T21:38:53Z
---

# Every integral carry at slope 17/32 has a controlled pole return

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4604_controlled_carry_return/_proof|_proof]]: Exact proof, controls and limitations of L4604.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
review or Lean warrant is claimed. The frontmatter is the exact statement;
the [argument](_proof.md) supplies its proof and scope.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/_index|The original-source excursion sketch]]
explains the implication toward L528 and the remaining actual-source gap.
This result does not settle L528.

## Roadmap

The stated proposition is complete at author standing. The linked sketch
keeps the occurrence and source-payment obligations separate.

## How to verify

Read the argument and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/evidence/_index|exact evidence scope]].
From the repository root, run:

~~~sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/evidence/main.py
~~~
