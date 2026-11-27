---
name: theory/g2_divergence/pole_excursions/L4623_conditional_dense_h1_chain
title: "A return-speed bound implies a real-complete formal H1 companion"
desc: "A return-speed bound implies a real-complete formal H1 companion."
tags: []
sources: []
id: "L4623"
statement: "Assume that the exact canonical return gaps g_r=N(r)+C(r) of L4620 satisfy g_r<=14r/5+12 for every r>=1. Concatenating U_r,V_r for r=60,61,62,... then gives formal paired parity tapes with the 49/64 phase at every boundary, finite full depth at every time, input D=12 at every boundary, and output D(t) tending to infinity. Both all-time multipliers tend to infinity and both reciprocal-multiplier series converge. The prescribed branch histories admit positive real completions, and every finite prefix has positive ordinary original realizers with m=(49n+1)/64<n. This is conditional on the unproved speed inequality; no infinite positive ordinary realization or conclusion about L528 follows."
status: "proved"
tier: 0
depends_on: ["L4620", "L4621"]
created: "2026-10-27T08:24:35Z"
updated: 2026-10-27T08:24:40Z
---

# A return-speed bound implies a real-complete formal H1 companion

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4623_conditional_dense_h1_chain/_proof|_proof]]: Exact argument, original guards, controls and scope.

***

**Statement.** Assume that the exact canonical return gaps g_r=N(r)+C(r) of L4620 satisfy g_r<=14r/5+12 for every r>=1. Concatenating U_r,V_r for r=60,61,62,... then gives formal paired parity tapes with the 49/64 phase at every boundary, finite full depth at every time, input D=12 at every boundary, and output D(t) tending to infinity. Both all-time multipliers tend to infinity and both reciprocal-multiplier series converge. The prescribed branch histories admit positive real completions, and every finite prefix has positive ordinary original realizers with m=(49n+1)/64<n. This is conditional on the unproved speed inequality; no infinite positive ordinary realization or conclusion about L528 follows.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent verification or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4620_dense_pole_closed_returns/_index|L4620]] supplies unconditional finite closure and the full input envelope; [[theory/g2_divergence/pole_excursions/L4621_dense_normalization_crossing/_index|L4621]] identifies the exact gap. [[theory/g2_divergence/pole_excursions/L4624_dense_return_speed/_index|L4624]] states the open speed assumption explicitly. This claim proves only the implication with that assumption.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/_index|The source-descent sketch]] gives the consequence and the remaining ordinary-source gap.

## Roadmap

The stated result is complete at author standing. It supplies no actual cofinal entrance or bounded-depth exit theorem for a divergent ordinary source.

## How to verify

Read the [argument](_proof.md) and replay [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/evidence/_index|the owned exact evidence]]. Finite tests do not imply an infinite realization or an all-parameter speed estimate.
