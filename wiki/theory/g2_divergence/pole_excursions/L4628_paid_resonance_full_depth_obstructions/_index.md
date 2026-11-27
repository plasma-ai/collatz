---
name: theory/g2_divergence/pole_excursions/L4628_paid_resonance_full_depth_obstructions
title: "Paid resonances and post-burst cuts have unbounded full depth"
desc: "Paid resonances and post-burst cuts have unbounded full depth."
tags: []
sources: []
id: "L4628"
statement: "For every q>=0 there are positive ordinary originals m=(17n-15)/32<n, with a paid P_81 entrance at time 406, input multiplier at least one through the specified prefix, and full D_x(407)=12, but D_y(407)>=33q-194. The input can be chosen to reach a power of two after that prefix. A second all-k family, with padding depending on k, keeps the same original 17/32 price and full input depth twelve at its post-P_81 cut, but the cut with present output depth four just before the first burst ends has full output depth at least 362+21k. The second family shadows the positive pole cycle 0100001, whose input multiplier is 9/128: at one fixed entry with available multiplier B0 and the hypothesis P_input>=1 throughout, k complete cycles require B0*(9/128)^k>=1. The families vary their original integers and supply no infinite ordinary realization or universal exit obstruction."
status: "proved"
tier: 0
depends_on: ["L4627"]
created: "2026-10-27T10:50:00Z"
updated: 2026-10-27T11:06:55Z
---

# Paid resonances and post-burst cuts have unbounded full depth

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4628_paid_resonance_full_depth_obstructions/_proof|_proof]]: Paid resonances and post-burst cuts have unbounded full depth.

***

**Statement.** For every q>=0 there are positive ordinary originals m=(17n-15)/32<n, with a paid P_81 entrance at time 406, input multiplier at least one through the specified prefix, and full D_x(407)=12, but D_y(407)>=33q-194. The input can be chosen to reach a power of two after that prefix. A second all-k family, with padding depending on k, keeps the same original 17/32 price and full input depth twelve at its post-P_81 cut, but the cut with present output depth four just before the first burst ends has full output depth at least 362+21k. The second family shadows the positive pole cycle 0100001, whose input multiplier is 9/128: at one fixed entry with available multiplier B0 and the hypothesis P_input>=1 throughout, k complete cycles require B0*(9/128)^k>=1. The families vary their original integers and supply no infinite ordinary realization or universal exit obstruction.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent verification or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4627_resonance_and_zero_budget/_index|L4627]] supplies the exact P0-to-P81 entrance. Both all-parameter extensions and their complete input-depth guards are proved in the argument.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/_index|The original-source sketch]] places this result at the full-depth and arithmetic-coverage gap.

## Roadmap

The stated result is complete at author standing. The separate original-source acquisition and later full-depth exit obligations remain open.

## How to verify

Read the [argument](_proof.md) and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/evidence/_index|the owned exact evidence]] from the repository root as documented there. The checks remain active under Python optimization. Finite successful tests do not prove an infinite ordinary realization or the open reset inequality.
