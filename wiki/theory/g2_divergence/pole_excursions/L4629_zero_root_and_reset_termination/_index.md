---
name: theory/g2_divergence/pole_excursions/L4629_zero_root_and_reset_termination
title: "Zero-root reduction and formal positive-pole reset termination"
desc: "Zero-root reduction and formal positive-pole reset termination."
tags: []
sources: []
id: "L4629"
statement: "At slope a=(17/32)*3^J and pole c of odd denominator, a formal output block of N zeros follows the own input itinerary of beta=c+1/a and ends at pole T^N(beta)-3^A_N/a. For c=-1 this is T^N(q_(J,N)), where q_(J,N)=-1-(2^N-1)/a; a following r output ones returns to pole -1 exactly when T^(N+r)(q_(J,N))=-1. If c>0, the first formal all-zero continuation with pole at most -1 is finite and its terminal exponent is at most zero. Formal availability does not imply occurrence on an actual output. At J=81,c=-1 the zero root reaches 31/17 in 169 steps with 82 input ones and then has a 31-step,18-one cycle; a fixed source with P_input>=1 bounds repetitions by its available prefix multiplier. Positivity and the denominator alone do not force contracting resets: the explicit local integer family with D=17*3^J, D+32<2^R<2D+32, c=(2^R-D-32)/D and N=R-5 has input 1^N, output 0^N and a first return to pole -1 with multiplier (3/2)^N>1."
status: "proved"
tier: 0
depends_on: ["L4628"]
created: "2026-10-27T10:50:00Z"
updated: 2026-10-27T11:06:55Z
---

# Zero-root reduction and formal positive-pole reset termination

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4629_zero_root_and_reset_termination/_proof|_proof]]: Zero-root reduction and formal positive-pole reset termination.

***

**Statement.** At slope a=(17/32)*3^J and pole c of odd denominator, a formal output block of N zeros follows the own input itinerary of beta=c+1/a and ends at pole T^N(beta)-3^A_N/a. For c=-1 this is T^N(q_(J,N)), where q_(J,N)=-1-(2^N-1)/a; a following r output ones returns to pole -1 exactly when T^(N+r)(q_(J,N))=-1. If c>0, the first formal all-zero continuation with pole at most -1 is finite and its terminal exponent is at most zero. Formal availability does not imply occurrence on an actual output. At J=81,c=-1 the zero root reaches 31/17 in 169 steps with 82 input ones and then has a 31-step,18-one cycle; a fixed source with P_input>=1 bounds repetitions by its available prefix multiplier. Positivity and the denominator alone do not force contracting resets: the explicit local integer family with D=17*3^J, D+32<2^R<2D+32, c=(2^R-D-32)/D and N=R-5 has input 1^N, output 0^N and a first return to pole -1 with multiplier (3/2)^N>1.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent verification or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4628_paid_resonance_full_depth_obstructions/_index|L4628]] identifies the actual positive-cycle phase and its fixed-entry growth obligation. The zero-root formula and termination argument are proved directly.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/_index|The original-source sketch]] places this result at the full-depth and arithmetic-coverage gap.

## Roadmap

The stated result is complete at author standing. The separate original-source acquisition and later full-depth exit obligations remain open.

## How to verify

Read the [argument](_proof.md) and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/evidence/_index|the owned exact evidence]] from the repository root as documented there. The checks remain active under Python optimization. Finite successful tests do not prove an infinite ordinary realization or the open reset inequality.
