---
name: theory/g2_divergence/pole_excursions/L4645_deep_complete_returns
title: "Expanding complete returns at arbitrarily large full depth"
desc: "Nondecreasing endpoint-depth corrections cannot make every paid complete Q return nonexpanding."
tags: []
sources: []
id: "L4645"
statement: "For every k>=1 and W>=0, the original 206-class construction has a positive ordinary finite history with k complete Q117 returns, unchanged original companion 0<m<n, every displayed input prefix multiplier at least one, original boundary price below (n+1)/10, input full depth at most 18 and boundary depth zero, and output full depth greater than W throughout those returns. At successive boundaries the output full depth increases by exactly 2688 while J=0 and c=-208. Consequently log2(P_n)-lambda*J+F(J,c,D_n,D_m) strictly increases on each return whenever F is nondecreasing in its last argument. The source can depend on k,W; no infinite ordinary realization is asserted."
status: "proved"
tier: 0
depends_on: ["L4640", "L4613"]
created: "2026-10-27T18:57:00Z"
updated: 2026-10-27T19:05:18Z
---

# Expanding complete returns at arbitrarily large full depth

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4645_deep_complete_returns/_proof|_proof]]: Exact argument, ordinary guards, controls and scope.

***

**Statement.** For every k>=1 and W>=0, the original 206-class construction has a positive ordinary finite history with k complete Q117 returns, unchanged original companion 0<m<n, every displayed input prefix multiplier at least one, original boundary price below (n+1)/10, input full depth at most 18 and boundary depth zero, and output full depth greater than W throughout those returns. At successive boundaries the output full depth increases by exactly 2688 while J=0 and c=-208. Consequently log2(P_n)-lambda*J+F(J,c,D_n,D_m) strictly increases on each return whenever F is nondecreasing in its last argument. The source can depend on k,W; no infinite ordinary realization is asserted.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent review or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4640_complete_boundary_replenishment/_index|L4640 supplies the Q117 identity, input-depth control and original acquisition words]]; [[theory/g2_divergence/pole_excursions/L4613_guarded_convergent_completions/_index|L4613 supplies arbitrarily large ordinary completions preserving the original modulus-103 guard and a zero terminal full depth]].

**Consequence.** Nondecreasing endpoint-depth corrections cannot make every paid complete Q return nonexpanding. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/witness_charges/_index|The source-descent sketch states the remaining acquisition and coverage gaps]].

## Roadmap

The stated local result is complete at author standing. It supplies no actual-source occurrence theorem, infinite ordinary realization, or proof of L528.

## How to verify

Read the [proof](_proof.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/witness_charges/evidence/_index|the exact evidence contract and retained inputs]]. The written arguments supply the unbounded conclusions; finite replays certify only their specified ordinary witnesses.
