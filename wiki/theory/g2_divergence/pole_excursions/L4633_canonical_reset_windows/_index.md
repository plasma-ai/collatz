---
name: theory/g2_divergence/pole_excursions/L4633_canonical_reset_windows
title: "The complete canonical binomial reset realizes every finite tail"
desc: "The complete canonical binomial reset realizes every finite tail."
tags: []
sources: []
id: "L4633"
statement: "For beta_J=(10*3^J+32)/(17*3^J), J=113+5k with k>=0, the first eight literal rational shortcut bits are 01000110 when J is odd and 01000100 when J is even. For either parity of J and every finite binary word V, some J in that progression, with J>|V|+8, has V immediately after those eight bits. Thus the complete canonical family has arbitrarily long input-one/output-zero factors before ternary clearing. This does not decide the all-parameter terminal reset tax L4630 or realize the words on one fixed ordinary source."
status: "proved"
tier: 0
depends_on: ["L4629"]
created: "2026-10-27T14:00:00Z"
updated: 2026-10-27T14:11:41Z
---

# The complete canonical binomial reset realizes every finite tail

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4633_canonical_reset_windows/_proof|_proof]]: Exact argument, integrality, controls and scope.

***

**Statement.** For beta_J=(10*3^J+32)/(17*3^J), J=113+5k with k>=0, the first eight literal rational shortcut bits are 01000110 when J is odd and 01000100 when J is even. For either parity of J and every finite binary word V, some J in that progression, with J>|V|+8, has V immediately after those eight bits. Thus the complete canonical family has arbitrarily long input-one/output-zero factors before ternary clearing. This does not decide the all-parameter terminal reset tax L4630 or realize the words on one fixed ordinary source.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent review or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4629_zero_root_and_reset_termination/_index|L4629]] supplies only the implication that a first formal crossing has nonpositive terminal exponent. The binary realization argument is proved here.

**Consequence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/_index|The original-source argument]] states how this result changes the exit construction and which coverage inputs remain open.

## Roadmap

The stated result is complete at author standing. Cofinal paid acquisition and later uniformly bounded full-depth exits on a prescribed divergent ordinary source remain open.

## How to verify

Read the [proof](_proof.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/evidence/_index|replay the exact owned evidence at its stated finite scope]]. The executable checks do not supply an infinite ordinary source or prove L528.
