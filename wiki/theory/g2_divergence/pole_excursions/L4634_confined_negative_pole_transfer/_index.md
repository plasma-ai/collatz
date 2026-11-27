---
name: theory/g2_divergence/pole_excursions/L4634_confined_negative_pole_transfer
title: "A confined negative pole window gives conditional full-depth transfer"
desc: "A confined negative pole window gives conditional full-depth transfer."
tags: []
sources: []
id: "L4634"
statement: "Suppose ordinary positive histories at aligned clocks satisfy y_s+1=(3^J_s/206)(x_s-c_s), with integer exponents updated by J_(s+1)=J_s+f_s-e_s for their literal input/output bits e_s,f_s. Let 0<=S<9, 0<=E<2/3 and jstar>=0 be fixed. At every output-odd state from a cut t onward, suppose c_s lies in [-1-S,-1+E] and its reduced denominator is 3^j_s with j_s<=jstar. Put jbar=max(1,jstar), A=ceil(log2(3)*(jbar-1)+1+log2((1+S)/(1-E))) and B=A+4. Then D_y(t)<=max(3B,D_x(t)+5B-3). No condition is imposed on the terminating output-even states. The hypotheses are sufficient and are not asserted to follow from original payment."
status: "proved"
tier: 0
depends_on: ["L4625"]
created: "2026-10-27T14:00:00Z"
updated: 2026-10-27T14:11:41Z
---

# A confined negative pole window gives conditional full-depth transfer

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4634_confined_negative_pole_transfer/_proof|_proof]]: Exact argument, integrality, controls and scope.

***

**Statement.** Suppose ordinary positive histories at aligned clocks satisfy y_s+1=(3^J_s/206)(x_s-c_s), with integer exponents updated by J_(s+1)=J_s+f_s-e_s for their literal input/output bits e_s,f_s. Let 0<=S<9, 0<=E<2/3 and jstar>=0 be fixed. At every output-odd state from a cut t onward, suppose c_s lies in [-1-S,-1+E] and its reduced denominator is 3^j_s with j_s<=jstar. Put jbar=max(1,jstar), A=ceil(log2(3)*(jbar-1)+1+log2((1+S)/(1-E))) and B=A+4. Then D_y(t)<=max(3B,D_x(t)+5B-3). No condition is imposed on the terminating output-even states. The hypotheses are sufficient and are not asserted to follow from original payment.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent review or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4625_exact_pole_shadows/_index|L4625]] supplies the literal pole/input agreement and its exact depth relation; the window and endpoint argument are proved here.

**Consequence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/_index|The original-source argument]] states how this result changes the exit construction and which coverage inputs remain open.

## Roadmap

The stated result is complete at author standing. Cofinal paid acquisition and later uniformly bounded full-depth exits on a prescribed divergent ordinary source remain open.

## How to verify

Read the [proof](_proof.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/evidence/_index|replay the exact owned evidence at its stated finite scope]]. The executable checks do not supply an infinite ordinary source or prove L528.
