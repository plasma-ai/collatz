---
name: theory/g2_divergence/L10297_bounded_run_block_z_reductions
title: "Bounded-run block families and generalized Z-number implications"
desc: "Three ordinary-source block families lie in the L528 class; Z numbers at 9/8 or 2187/2048 would give native divergent positive block orbits."
tags: []
sources: []
id: L10297
statement: |
  Let T be the positive shortcut 3x+1 map. Any positive integer orbit whose
  entire parity word concatenates blocks from {1101110,1110110},
  {110,101}, or {11110111000,11110110100} diverges and has cofinally
  many full-pd times of depth at most 3, 3, or 4 respectively.
  Here d_t=v2(T^t(n)+1) and full pd means d_(k+h)<=d_k+floor(2h/3)
  for every h>=0. Thus L528 would exclude each family.
  Define a Z_(p/q)-number as lambda>0 with {lambda(p/q)^j}<1/q for
  all integers j>=0. Existence of a Z_(9/8)-number, or of a
  Z_(2187/2048)-number, implies existence of a divergent positive integer
  orbit in the second, or third, block family respectively. In particular
  L528 implies nonexistence of Z numbers at both of those bases.
  No exclusion of a family, no Z-number nonexistence, and no implication
  to the classical base 3/2 instance is proved by this reduction.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:50:00Z
updated: 2026-12-04T03:27:45Z
---

# Bounded-run block families and generalized Z-number implications

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10297_bounded_run_block_z_reductions/_proof|_proof]]: Three ordinary-source block families lie in the L528 class; Z numbers at 9/8 or 2187/2048 would give native divergent positive block orbits.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is asserted.

Read the [argument](_proof.md) for definitions, quantifiers and limits.



## How to verify

Read the argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/evidence/_index|shared exact evidence]]
recomputes the stated finite controls with rational coefficients and native
integer orbits. It does not infer an infinite bound from sampled prefixes.

## Roadmap

The stated result is complete at author scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/_index|signed transport sketch]] locates its role and the remaining
quantitative supplier. No result here proves L528 or an ordinary-source
block exclusion. The statement proves no implication to the classical
base 3/2.
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/z_number_bridge|The research page on the Z-number bridge reports one route to such an implication and the lemma at which it stops]];
no second reader has read those reports, and none gives the implication.
