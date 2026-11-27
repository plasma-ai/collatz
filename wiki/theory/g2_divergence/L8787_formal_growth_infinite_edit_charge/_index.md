---
name: theory/g2_divergence/L8787_formal_growth_infinite_edit_charge
title: "Formal multiplier growth need not give finite edit charge"
desc: "A formal zero-insertion pair has growing multipliers and bounded depth but infinite output height charge."
tags: []
sources: []
id: L8787
statement: |
  There are formal input and pure-zero-insertion output words with odd runs
  of length at most eight, clock drawdown zero, multipliers tending to infinity,
  and odd-position lag at most half the logarithm base two of the input
  multiplier, whose input additive height sum is finite but output additive
  height sum and positive edit charge are infinite.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:49:18Z
updated: 2026-10-28T06:49:18Z
---

# Formal multiplier growth need not give finite edit charge

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8787_formal_growth_infinite_edit_charge/_proof|_proof]]: Exact argument, scope and controls at author standing.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent review or
formal verification is claimed. The target L528 remains open.

## How to verify

Read the [argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/signed_zero_edits/evidence/_index|shared exact evidence]]
replays the finite witnesses at its stated scope. Its passing finite checks
do not prove an infinite realization or a whole-target supplier.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/signed_zero_edits/_index|original-integer signed-edit sketch]] explains this
result's role and its missing source-selection premise. This statement has
no remaining mathematical gap at its recorded author standing.
