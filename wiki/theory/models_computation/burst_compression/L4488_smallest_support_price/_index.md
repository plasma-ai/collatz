---
name: theory/models_computation/burst_compression/L4488_smallest_support_price
title: "The smallest terminal support always pays"
desc: "An exact alternating-packet counterexample separates parity solvability from its full integer price."
tags: []
sources: []
id: L4488
statement: |
  For every n>=3 divisible by 3 and every binary word, use M=18n,
  b=ceil(n/2), c=n-b+1 and u_h=h*(h-1)/2+C_{M+h}-C_M at q=8/9.
  There is a nonzero integer r supported on {c,...,c+n} with
  sum_k r_k*q^u_{i-k}=0 for 1<=i<=n and
  norm_infinity(r)<=R_n=9^(n^2+1)*2^(16n^2).
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T08:15:24Z
updated: 2026-10-28T08:15:24Z
---

# The smallest terminal support always pays

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4488_smallest_support_price/_refutation|_refutation]]: An exact alternating-packet counterexample separates parity solvability from its full integer price.

***

**Statement.** For every n>=3 divisible by 3 and every binary word, use M=18n, b=ceil(n/2), c=n-b+1 and u_h=h*(h-1)/2+C_{M+h}-C_M at q=8/9. There is a nonzero integer r supported on {c,...,c+n} with sum_k r_k*q^u_{i-k}=0 for 1<=i<=n and norm_infinity(r)<=R_n=9^(n^2+1)*2^(16n^2).

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification.

The [complete argument](_refutation.md) states the scope and limitations. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/terminal_blocks/evidence/_index|The exact evidence]] rechecks finite instances; it does not establish a cofinal supplier.

## Roadmap

The universal smallest-support statement is refuted. It imposes neither a counterexample to cofinal success nor a failure of larger supports. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/terminal_blocks/selection|The exact same packet has a paid repair on one additional coordinate]].
