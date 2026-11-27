---
name: theory/g2_divergence/L4530_guarded_tenth_delay_source
title: "A guarded paid source beyond the ninth delay"
desc: "An original source in the one-modulo-three class admits a depth-nine literal B pullback with weighted height below one six-thousandth of its own."
tags: []
sources: []
id: L4530
statement: |
  For the positive shortcut Collatz map put d(x)=v2(x+1),
  J(x)=(x+1)^9/2^(8d(x)), and B(x)=x+Tx+T^2x-T^4x-T^5x.
  Suppose n>0, n=48543 mod2^17, and n=98382046 mod3^17.
  Then m=(570425344n-490489795)/129140163 is a positive
  integer of depth nine, follows the literal word
  111111111011111000100011010001011110010 to B(T^9 n),
  and satisfies J(m)<J(n)/6000. The input n=53132881345951
  has the prefix 111110 (110)^10 1110 110 11 and gives
  m=234693385972223. If the entire input future from T^9 n
  consists of unit-gap depth-two or depth-three returns, m is
  divergent H2. The congruence conditions are not asserted for
  every hypothetical minimum-J divergent H2 input.
status: proved
tier: 0
depends_on: [L4500]
created: 2026-10-27T11:45:00Z
updated: 2026-10-27T11:54:14Z
---

# A guarded paid source beyond the ninth delay

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4530_guarded_tenth_delay_source/_proof|_proof]]: An exact 39-step word and a strict rational slope bound prove the guarded source family.

***

**Standing.** Author-recorded construction by Plasma AI, tier 0.
No independent review, infinite positive example, or whole-L528
exclusion is asserted. The finite input in the statement illustrates
the original-source arithmetic only.

The [proof](_proof.md) establishes the whole congruence class, not
just the displayed representative. The extra odd steps use an actual
condition on the original integer modulo $3^{17}$.

**Dependency role.**
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500 supplies the literal divergent H2 B continuation under the entire D23 hypothesis]].
The construction supplies no such future from arbitrary H2 data.

The original source is one modulo three, so its guard is compatible
with the elementary necessary congruence for
[[theory/g2_divergence/L4523_depth_weighted_source_minimum/_index|L4523's proper-height minimum]].
This compatibility does not assert that the finite representative is
itself such a minimum.

[[theory/g2_divergence/L4529_changed_phase_pullback_boundary/_index|L4529 excludes paid exit pullbacks within the original odd allowance after nine delays]].
This source lies outside that allowance. It first joins an earlier
point of the same B companion; literal continuation reaches the later
exit. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/weighted_source_order|weighted-source sketch]]
retains the unproved universal arithmetic and profile coverage.

## How to verify

Read the proof and run the shared exact entry point from the repository
root:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4529_changed_phase_pullback_boundary/evidence/main.py
~~~

## Roadmap

The displayed family is complete at author standing. The uncovered
original congruences and arbitrary H2 futures remain open.
