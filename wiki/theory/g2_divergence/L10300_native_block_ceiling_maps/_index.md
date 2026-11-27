---
name: theory/g2_divergence/L10300_native_block_ceiling_maps
title: "Native bounded-run languages as guarded ceiling maps"
desc: "Exact ordinary-source equivalences identify two complete approximate-multiplication maps and a third map on one invariant residue class."
tags: []
sources: []
id: L10300
statement: |
  For the positive shortcut 3x+1 map, an infinite positive ordinary orbit with parity
  blocks in {110,101} exists iff ceil(9g/8), allowed at g mod8 in {0,7},
  runs forever from a positive integer. The analogous equivalence for
  {11110111000,11110110100} uses ceil(2187g/2048), allowed at residues
  {0,221} mod2048. The language {1101110,1110110} is equivalent to
  ceil((243g-9)/128), allowed at residues {19,88} mod128; at interior block
  starts x=36g-5. Equivalently it is ceil(243h/128), allowed at residues
  {0,127} mod128, on the positive invariant class h=106 mod115, with
  h=115g-9. These are definition-level reductions, not termination results.
  L528 implies all three exclusions and hence termination of these guarded
  maps in the stated domains; nontermination in any stated domain refutes
  L528. Termination of the first two maps implies, respectively, no
  Z_(9/8) and no Z_(2187/2048). No classical 3/2 implication is asserted.
status: proved
tier: 0
depends_on: [L10297]
created: 2026-10-28T22:53:06Z
updated: 2026-10-28T22:58:25Z
---

# Native bounded-run languages as guarded ceiling maps

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10300_native_block_ceiling_maps/_proof|_proof]]: Exact ordinary-source equivalences identify two complete approximate-multiplication maps and a third map on one invariant residue class.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
formal verification is asserted.

Read the [argument](_proof.md) for the complete statement, proof and limits.

## How to verify

Read the argument and run the [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/evidence/_index|shared evidence]].
The finite tests supplement the proof; they do not establish an infinite
original-source mass bound.

## Roadmap

The stated result is complete at author scope. Its role and the remaining
quantitative gap are in the [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/_index|joint Schur sketch]].
Neither L528 nor any of the three full ordinary infinite block exclusions
is proved here.
