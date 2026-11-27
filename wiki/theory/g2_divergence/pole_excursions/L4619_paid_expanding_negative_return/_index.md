---
name: theory/g2_divergence/pole_excursions/L4619_paid_expanding_negative_return
title: "A paid negative-pole return can expand and raise its exponent"
desc: "A paid negative-pole return can expand and raise its exponent."
tags: []
sources: []
id: "L4619"
statement: "The paired words W=011111110101100110010110010111110111 and Z=110111111110111111111111111111111111 carry pole-10 at slope 3^12/206 to pole-10 at slope 3^22/206, have common length 36 and respective weights 24,34, and keep every intermediate pole at most-1. Their input multiplier is 3^24/2^36>4. They have a positive original realization after the entire W0 prefix of L4617, with n=6 mod 103, the same 0<m=A(T^36(n))<n, every input prefix multiplier through the return at least one, and K_m(1032)/K_n(953)<1/10. More generally, any equal-length return from pole-10 at exponent J to exponent J'=J+O(Z)-O(W)>=0 obeys 3^J'*(-10*3^O(W)+C(W)+10*2^|W|)=206*(C(Z)+2^|Z|-3^O(Z)). This finite expanding return supplies no cofinal occurrence theorem."
status: "proved"
tier: 0
depends_on: ["L4617", "L4618"]
created: "2026-10-27T08:24:35Z"
updated: 2026-10-27T08:24:40Z
---

# A paid negative-pole return can expand and raise its exponent

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4619_paid_expanding_negative_return/_proof|_proof]]: Exact argument, original guards, controls and scope.

***

**Statement.** The paired words W=011111110101100110010110010111110111 and Z=110111111110111111111111111111111111 carry pole-10 at slope 3^12/206 to pole-10 at slope 3^22/206, have common length 36 and respective weights 24,34, and keep every intermediate pole at most-1. Their input multiplier is 3^24/2^36>4. They have a positive original realization after the entire W0 prefix of L4617, with n=6 mod 103, the same 0<m=A(T^36(n))<n, every input prefix multiplier through the return at least one, and K_m(1032)/K_n(953)<1/10. More generally, any equal-length return from pole-10 at exponent J to exponent J'=J+O(Z)-O(W)>=0 obeys 3^J'*(-10*3^O(W)+C(W)+10*2^|W|)=206*(C(Z)+2^|Z|-3^O(Z)). This finite expanding return supplies no cofinal occurrence theorem.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent verification or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4617_fixed_source_residual_guard/_index|L4617]] supplies the original prefix, aligned pole state and price convention; [[theory/g2_divergence/pole_excursions/L4618_even_step_integer_poles/_index|L4618]] supplies the correct even-run cancellation law and the explicit original source construction.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/residual_arithmetic/_index|The source-descent sketch]] gives the consequence and the remaining ordinary-source gap.

## Roadmap

The stated result is complete at author standing. It supplies no actual cofinal entrance or bounded-depth exit theorem for a divergent ordinary source.

## How to verify

Read the [argument](_proof.md) and replay [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/residual_arithmetic/evidence/_index|the owned exact evidence]]. Finite tests do not imply an infinite realization or an all-parameter speed estimate.
