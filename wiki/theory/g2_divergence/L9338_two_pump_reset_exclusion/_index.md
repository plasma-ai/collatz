---
name: theory/g2_divergence/L9338_two_pump_reset_exclusion
title: "Exclusion of two repeated-block reset templates"
desc: "Endpoint integrality and an effective logarithmic bound reduce both orders of the 110 and 10 repeated blocks to finite exact boxes, excluding a specified y=x-1 reset."
tags: []
sources: []
id: L9338
statement: |
  Let T be the positive shortcut 3x+1 map. There are no positive
  even integers x and positive integers p,q for which y=x-1
  follows the literal parity word (110)^p(10)^q or (10)^q(110)^p
  and its final value is x/2-1>0. The input advance is one even
  step; the complete output advance is 3p+2q. The exclusion uses
  L328's effective measure for log2(3), with its published-source
  qualification, and exact finite arithmetic. It concerns only
  these two word templates and the endpoint row y=x-1.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:42:26Z
---

# Exclusion of two repeated-block reset templates

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9338_two_pump_reset_exclusion/_proof|_proof]]: Dyadic divisibility forces exponentially small multiplier defects; L328 makes both repeat counts bounded, leaving two exact finite boxes.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The [proof](_proof.md)
reduces the infinite parameter ranges to two explicit exact boxes, checked
by the shared
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/evidence/_index|evidence entry point]].

**Dependency role.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's strict effective irrationality measure]]
supplies the lower bound on $1-2(9/8)^p(3/4)^q$. Its derivation consumes
Rhin's published proposition; this result does not independently verify
that source proof or acquire L328's tier.

## Roadmap

The two stated templates are excluded. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/repeated_word_bridges|repeated-word account]]
explains why this does not exclude arbitrary interleavings or long
pointwise bridges. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/merger_hits|irregular actual reset and its merger]]
remain a concrete alternative outside these templates.
