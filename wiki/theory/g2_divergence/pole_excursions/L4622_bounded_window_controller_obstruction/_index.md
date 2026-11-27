---
name: theory/g2_divergence/pole_excursions/L4622_bounded_window_controller_obstruction
title: "No universal bounded-window exponent decrement"
desc: "No universal bounded-window exponent decrement."
tags: []
sources: []
id: "L4622"
statement: "For every integer horizon h>=1 there exists a ternary-unit carry B<0 and an integer d>h with 0<-B/(49*3^d)<1/2 such that every possible output word of length h in the affine state y=(49*3^d*x+B)/64 forces d_t>=d at every t<=h. Every such finite word has a positive ordinary integer realization of that initial state. Hence no controller can guarantee a strict decrease of d within a fixed horizon uniformly over these reduced positive-shadow states. No paid acquisition of these states from the canonical 49/64 return is asserted."
status: "proved"
tier: 0
depends_on: ["L4620"]
created: "2026-10-27T08:24:35Z"
updated: 2026-10-27T08:24:40Z
---

# No universal bounded-window exponent decrement

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4622_bounded_window_controller_obstruction/_proof|_proof]]: Exact argument, original guards, controls and scope.

***

**Statement.** For every integer horizon h>=1 there exists a ternary-unit carry B<0 and an integer d>h with 0<-B/(49*3^d)<1/2 such that every possible output word of length h in the affine state y=(49*3^d*x+B)/64 forces d_t>=d at every t<=h. Every such finite word has a positive ordinary integer realization of that initial state. Hence no controller can guarantee a strict decrease of d within a fixed horizon uniformly over these reduced positive-shadow states. No paid acquisition of these states from the canonical 49/64 return is asserted.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent verification or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4620_dense_pole_closed_returns/_index|L4620]] supplies only the affine exponent convention and exact bit update. The resonant-state construction and its positive finite realizers are proved here.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/_index|The source-descent sketch]] gives the consequence and the remaining ordinary-source gap.

## Roadmap

The stated result is complete at author standing. It supplies no actual cofinal entrance or bounded-depth exit theorem for a divergent ordinary source.

## How to verify

Read the [argument](_proof.md) and replay [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/evidence/_index|the owned exact evidence]]. Finite tests do not imply an infinite realization or an all-parameter speed estimate.
