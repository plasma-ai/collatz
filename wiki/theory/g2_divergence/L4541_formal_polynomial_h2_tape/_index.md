---
name: theory/g2_divergence/L4541_formal_polynomial_h2_tape
title: "A word-complete formal H2 tape with polynomial growth"
desc: "A formal tape has polynomial multipliers, finite completion and positive forward-minimum lifts, while forced source bits exclude an ordinary infinite realizer."
tags: []
sources: []
id: L4541
statement: |
  There is an explicit binary tape e_t containing every finite binary
  word, with cofinal positions a having full formal depth envelope
  sup_(h>=0)(3d_(a+h)-2h)<=6, and multiplier
  P(t)=3^(sum_(h<t)e_h)/2^t satisfying eventually
  (t+1)^3/16<=P(t)<=16(t+1)^5. Its formal shifted completion is finite.
  Every finite prefix can be extended to include its next zero and
  lifted to an ordinary positive source of depth two, divisible by
  three, whose forward odd part is never smaller over that prefix.
  The compatible infinite 2-adic source has ones at unbounded binary
  positions, so this tape is not the literal orbit tape of any
  ordinary nonnegative integer.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:15:00Z
updated: 2026-10-27T18:18:06Z
---

# A word-complete formal H2 tape with polynomial growth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4541_formal_polynomial_h2_tape/_proof|_proof]]: A formal tape has polynomial multipliers, finite completion and positive forward-minimum lifts, while forced source bits exclude an ordinary infinite realizer.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent
review or whole-target proof is asserted.

This tests formal growth hypotheses and finite integer lifting. It is neither a divergent positive integer example nor an ordinary-integer coasting theorem.

**Dependency role.** All multiplier, depth, lifting and source-bit estimates are derived directly. No growth theorem about an actual divergent integer is assumed.

## How to verify

Read the [argument](_proof.md), then run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/evidence/_index|exact replay]]. Finite tests check
identities and witnesses; the quantified conclusion rests on the argument.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/_index|supplier analysis]] retains the original-source
and whole-future obligations that remain open.
