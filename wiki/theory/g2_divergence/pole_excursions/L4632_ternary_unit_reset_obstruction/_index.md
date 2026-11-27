---
name: theory/g2_divergence/pole_excursions/L4632_ternary_unit_reset_obstruction
title: "Ternary units forbid the exact positive-exponent free reset"
desc: "Ternary units forbid the exact positive-exponent free reset."
tags: []
sources: []
id: "L4632"
statement: "For positive ordinary x,y with y not divisible by three and integer J>0, the residual C=206y-3^J(x+1) is nonzero modulo three; in particular the state y=(3^J/206)(x+1) is impossible. On a literal paired interval 1^h/0^h with J>=h, C becomes C/2^h, so h<=v2(C) when C is nonzero. Nevertheless, for every J>=1 there are positive ordinary local pairs with C=2^J following 1^J/0^J to J=0,C=1, and these can have power-of-two output and full output depth zero. No original acquisition or shallow input condition is asserted for this local family."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T14:00:00Z"
updated: 2026-10-27T14:11:41Z
---

# Ternary units forbid the exact positive-exponent free reset

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4632_ternary_unit_reset_obstruction/_proof|_proof]]: Exact argument, integrality, controls and scope.

***

**Statement.** For positive ordinary x,y with y not divisible by three and integer J>0, the residual C=206y-3^J(x+1) is nonzero modulo three; in particular the state y=(3^J/206)(x+1) is impossible. On a literal paired interval 1^h/0^h with J>=h, C becomes C/2^h, so h<=v2(C) when C is nonzero. Nevertheless, for every J>=1 there are positive ordinary local pairs with C=2^J following 1^J/0^J to J=0,C=1, and these can have power-of-two output and full output depth zero. No original acquisition or shallow input condition is asserted for this local family.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent review or Lean warrant is claimed.

**Dependency roles.** The proof is self-contained.

**Consequence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/_index|The original-source argument]] states how this result changes the exit construction and which coverage inputs remain open.

## Roadmap

The stated result is complete at author standing. Cofinal paid acquisition and later uniformly bounded full-depth exits on a prescribed divergent ordinary source remain open.

## How to verify

Read the [proof](_proof.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/evidence/_index|replay the exact owned evidence at its stated finite scope]]. The executable checks do not supply an infinite ordinary source or prove L528.
