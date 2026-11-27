---
name: theory/g2_divergence/L4529_changed_phase_pullback_boundary
title: "The exact delay boundary within the original odd allowance"
desc: "At the changed depth-three B phase, a smaller weighted source using at most the original odd count exists exactly through the ninth delay."
tags: []
sources: []
id: L4529
statement: |
  Let T be the positive shortcut Collatz map, d(x)=v2(x+1),
  J(x)=(x+1)^9/2^(8d(x)), and B(x)=x+Tx+T^2x-T^4x-T^5x.
  Let k>=1 and let the literal parity word of a positive integer n
  begin 111110 (110)^k 1110 110 11. Put y=B(T^(6+3k)n).
  There is a positive integer m with J(m)<J(n) and T^ell(m)=y
  for some ell>=0, using at most 5+2k odd steps in those ell
  literal steps, if and only if k<=9. No length or intermediate
  height bound is imposed. Extra odd steps are outside the exclusion.
status: proved
tier: 0
depends_on: [L4526]
created: 2026-10-27T11:45:00Z
updated: 2026-10-27T11:54:14Z
---

# The exact delay boundary within the original odd allowance

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4529_changed_phase_pullback_boundary/_proof|_proof]]: A uniform signed-product bound leaves 65 shadows; the depth-mismatch cases reduce to six explicit words.

[[theory/g2_divergence/L4529_changed_phase_pullback_boundary/evidence/_index|evidence/]]: Twenty analytic constants, all 65 rational shadows, the twelve short words, and the complete guarded source identity are recomputed exactly.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The analytic
reduction and complete finite rational replay have no independent review
or Lean warrant. The target L528 remains open.

**Dependency role.**
[[theory/g2_divergence/L4526_profile_change_source_pullbacks/_index|L4526 supplies the positive construction for every delay from one through nine]].
The [proof](_proof.md) excludes all subsequent delays within the stated
odd allowance. Its reduction leaves 65 rational candidates, independently
of the inverse length and delay. Their exact orbits and the final short
words are checked by the local evidence.

This extends the repeated-depth-two obstruction of
[[theory/g2_divergence/L4525_negative_shadow_pullback_barrier/_index|L4525 to the changed depth-three phase, where shadow and actual depths can differ]].
The difference is handled explicitly, rather than assuming depth transport
at the last three inverse steps.

The exclusion does not eliminate paid original sources.
[[theory/g2_divergence/L4530_guarded_tenth_delay_source/_index|L4530 supplies a guarded source beyond this allowance at a tenth-delay input in the one-modulo-three class]].
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/weighted_source_order|weighted-source sketch]]
keeps original arithmetic coverage and the entire controlled future as
separate open obligations.

## How to verify

Read the proof and run from the repository root:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4529_changed_phase_pullback_boundary/evidence/main.py
~~~

## Roadmap

The stated boundary is complete at author standing. No exclusion of
extra-odd pullbacks or arbitrary H2 inputs is claimed.
