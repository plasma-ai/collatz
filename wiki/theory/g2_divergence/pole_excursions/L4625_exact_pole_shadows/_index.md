---
name: theory/g2_divergence/pole_excursions/L4625_exact_pole_shadows
title: "Exact pole shadows and a sufficient full-envelope test"
desc: "Exact pole shadows and a sufficient full-envelope test."
tags: []
sources: []
id: "L4625"
statement: "For ordinary positive x,y and a positive rational a with y+1=a(x-c), c of odd denominator, the literal parity histories of x and c first disagree at lambda=v2(x-c), and d(y)=v2(a)+lambda. If an ordinary input has D_x(t)<=W and the pole at each future paired cut t+s has depth greater than (W+2s+2u_s)/3 after u_s own steps, then 3d_y(t+s)-2s<=W+5u_s+3v2(a_(t+s)). Thus a uniform nonnegative bound C on the last two terms gives D_y(t)<=W+C. This is a sufficient test, not an occurrence theorem or a necessary certificate. Every reduced rational with denominator a power of three reaches an integer under its own literal shortcut itinerary, without a classification of its subsequent integer orbit."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T10:50:00Z"
updated: 2026-10-27T11:06:55Z
---

# Exact pole shadows and a sufficient full-envelope test

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4625_exact_pole_shadows/_proof|_proof]]: Exact pole shadows and a sufficient full-envelope test.

***

**Statement.** For ordinary positive x,y and a positive rational a with y+1=a(x-c), c of odd denominator, the literal parity histories of x and c first disagree at lambda=v2(x-c), and d(y)=v2(a)+lambda. If an ordinary input has D_x(t)<=W and the pole at each future paired cut t+s has depth greater than (W+2s+2u_s)/3 after u_s own steps, then 3d_y(t+s)-2s<=W+5u_s+3v2(a_(t+s)). Thus a uniform nonnegative bound C on the last two terms gives D_y(t)<=W+C. This is a sufficient test, not an occurrence theorem or a necessary certificate. Every reduced rational with denominator a power of three reaches an integer under its own literal shortcut itinerary, without a classification of its subsequent integer orbit.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent verification or Lean warrant is claimed.

**Dependency roles.** The proof is self-contained. The full original-unit application uses [[theory/g2_divergence/pole_excursions/L4617_fixed_source_residual_guard/_index|L4617 as a specified input history]], not as a general occurrence premise.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/_index|The original-source sketch]] places this result at the full-depth and arithmetic-coverage gap.

## Roadmap

The stated result is complete at author standing. The separate original-source acquisition and later full-depth exit obligations remain open.

## How to verify

Read the [argument](_proof.md) and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/evidence/_index|the owned exact evidence]] from the repository root as documented there. The checks remain active under Python optimization. Finite successful tests do not prove an infinite ordinary realization or the open reset inequality.
