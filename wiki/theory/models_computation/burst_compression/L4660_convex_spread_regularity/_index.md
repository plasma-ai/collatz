---
name: theory/models_computation/burst_compression/L4660_convex_spread_regularity
title: "Convex exponent spread does not bound kernel regularity"
desc: "Convex exponent spread does not bound kernel regularity."
tags: []
sources: []
id: L4660
statement: |
  For every n>=2 and every nonnegative discretely convex sequence (u_h) indexed by h=1-2n,...,n for which A(Y)_{ik}=Y^u_(i-k) has full row rank, the largest polynomial kernel minimal index over Q[Y] is at most max(u_h)-min(u_h).
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:52:15Z
---

# Convex exponent spread does not bound kernel regularity

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4660_convex_spread_regularity/_refutation|_refutation]]: A full exact module has eight degree-one generators and a degree-twenty-four generator at exponent spread nineteen.

***

**Statement.** For every n>=2 and every nonnegative discretely convex sequence (u_h) indexed by h=1-2n,...,n for which A(Y)_{ik}=Y^u_(i-k) has full row rank, the largest polynomial kernel minimal index over Q[Y] is at most max(u_h)-min(u_h).

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification is claimed.

The exact $n=8$ counterexample in the refutation has spread 19 and largest index 24. Its long constant slopes are forbidden for binary ramps, so it does not refute the binary bound $d_{\max}\le2n^2$.

**Evidence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/evidence/_index|The complete exact polynomial basis and a prime-field module certificate retain the counterexample]].

## Roadmap

The displayed general statement is refuted at author standing. A repaired binary-window bound must use the binary increment restriction, not convexity alone.
