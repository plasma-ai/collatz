---
name: theory/g2_divergence/L4545_bounded_lag_formal_depth_separation
title: "Bounded formal lag does not transfer shallow full envelopes"
desc: "Two explicit formal tapes have bounded count difference and positive exponential multipliers, but opposite full depth-envelope behavior."
tags: []
sources: []
id: L4545
statement: |
  There exist explicit infinite binary tapes x,y with
      O_x(t)-O_y(t) in {-2,-1,0} for every t, each with
      liminf log(P(t))/t>0, for which D_x(t)=0 at a cofinal sequence
      of times while D_y(t) tends to infinity. Here P=3^O/2^t and
      D(t)=sup_{h>=0}(3d(t+h)-2h), using the one-run length d of
      the formal tape. The pair is not the literal pair of T(n) and
      (n-1)/2 for any positive n with d(n)>=2. This refutes only a
      transfer based on the count, multiplier and envelope data alone.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:40:00Z
updated: 2026-10-27T20:52:49Z
---

# Bounded formal lag does not transfer shallow full envelopes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4545_bounded_lag_formal_depth_separation/_proof|_proof]]: Two explicit formal tapes have bounded count difference and positive exponential multipliers, but opposite full depth-envelope behavior.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent
review, formal verification, or whole-target solution is asserted.

## How to verify

Read the [argument](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paired_source_charge/evidence/_index|exact evidence]] checks the stated finite examples
and controls. Quantified conclusions rest on the argument, not on a finite search.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paired_source_charge/_index|paired-source argument]] explains the implication for
original-source descent and the missing coverage. L528 remains open.
