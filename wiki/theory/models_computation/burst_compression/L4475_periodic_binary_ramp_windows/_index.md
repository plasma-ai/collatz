---
name: theory/models_computation/burst_compression/L4475_periodic_binary_ramp_windows
title: "Integer exclusion for recurring binary-ramp windows of period at most nine"
desc: "Sparse Gaussian forms pay the original prefix and exclude integer values on cofinal periodic windows, including non-eventually-periodic inputs."
tags: []
sources: []
id: L4475
statement: |
  Let epsilon be an infinite binary sequence, C_j=sum_{i<j}epsilon_i,
  q=8/9, z=128/243 and F(X)=sum_{j>=0}q^(j*(j-1)/2+C_j)X^j.
  Suppose that for arbitrarily large integers n some r in {1,...,9}
  makes epsilon r-periodic on the integer interval [(18-r)n,19n).
  The period word, phase and r may depend on n. Then the value of F(z)
  in Q_2 is not an ordinary integer. In particular this holds for every
  eventually periodic epsilon of period at most nine.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:32:00Z
updated: 2026-10-28T01:39:26Z
---

# Integer exclusion for recurring binary-ramp windows of period at most nine

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4475_periodic_binary_ramp_windows/_proof|_proof]]: Exact coefficient valuations cancel their scaling price and leave an unbounded ordinary-integer margin.

***

**Statement.** Let epsilon be an infinite binary sequence, C_j=sum_{i<j}epsilon_i, q=8/9, z=128/243 and F(X)=sum_{j>=0}q^(j*(j-1)/2+C_j)X^j. Suppose that for arbitrarily large integers n some r in {1,...,9} makes epsilon r-periodic on the integer interval [(18-r)n,19n). The period word, phase and r may depend on n. Then the value of F(z) in Q_2 is not an ordinary integer. In particular this holds for every eventually periodic epsilon of period at most nine.

**Current verification record.** Author-recorded, tier 0. The complete argument has no independent review or formal verification.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/evidence/_index|exact refinements checker]] retains the local words, complete coefficients, denominators, full evaluated gcds and finite coverage. Finite tests do not replace the infinite argument.

The [complete proof](_proof.md) is explicit: all coefficient valuations,
original denominators and infinite-tail costs are retained. The conclusion
concerns the original series, rather than a series restarted at a window.

## Roadmap

This settles a restricted part of source avoidance for binary ramps. It does
not cover arbitrary binary perturbations or arbitrary no-33 runs. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/periodic_limits|period-ten and multiplier controls]] show the scope
of the sparse construction and a tested polynomial repair. The reduction
from general H2 to a handled arithmetic class remains open.
