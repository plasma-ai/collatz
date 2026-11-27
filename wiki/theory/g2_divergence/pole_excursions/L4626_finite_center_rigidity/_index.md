---
name: theory/g2_divergence/pole_excursions/L4626_finite_center_rigidity
title: "Finite normalized poles and centers cannot carry unbounded slopes"
desc: "Finite normalized poles and centers cannot carry unbounded slopes."
tags: []
sources: []
id: "L4626"
statement: "For synchronous positive ordinary histories tied by y+1=a(x-c), a=a0*3^J, if c ranges over a finite rational set at boundaries of uniformly bounded positive spacing and output odd runs are uniformly bounded, then all slopes are in a finite set. More generally, if a divergent ordinary input and an ordinary output satisfy y_t=a0*3^J_t*(x_t-b_i)+d_i at every time for finitely many rational center pairs (b_i,d_i), a0>0, and J_(t+1)=J_t+f_t-e_t for their actual parities, then J_t is bounded. This also holds for uniformly bounded block spacing with the exact same exponent updates. Infinitely many centers and unbounded block spacing are outside the conclusion."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T10:50:00Z"
updated: 2026-10-27T11:06:55Z
---

# Finite normalized poles and centers cannot carry unbounded slopes

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4626_finite_center_rigidity/_proof|_proof]]: Finite normalized poles and centers cannot carry unbounded slopes.

***

**Statement.** For synchronous positive ordinary histories tied by y+1=a(x-c), a=a0*3^J, if c ranges over a finite rational set at boundaries of uniformly bounded positive spacing and output odd runs are uniformly bounded, then all slopes are in a finite set. More generally, if a divergent ordinary input and an ordinary output satisfy y_t=a0*3^J_t*(x_t-b_i)+d_i at every time for finitely many rational center pairs (b_i,d_i), a0>0, and J_(t+1)=J_t+f_t-e_t for their actual parities, then J_t is bounded. This also holds for uniformly bounded block spacing with the exact same exponent updates. Infinitely many centers and unbounded block spacing are outside the conclusion.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent verification or Lean warrant is claimed.

**Dependency roles.** The word equation and finite-center proof are self-contained. The conclusion limits a proposed controller; it does not supply a controller for the target source.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/_index|The original-source sketch]] places this result at the full-depth and arithmetic-coverage gap.

## Roadmap

The stated result is complete at author standing. The separate original-source acquisition and later full-depth exit obligations remain open.

## How to verify

Read the [argument](_proof.md) and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/evidence/_index|the owned exact evidence]] from the repository root as documented there. The checks remain active under Python optimization. Finite successful tests do not prove an infinite ordinary realization or the open reset inequality.
