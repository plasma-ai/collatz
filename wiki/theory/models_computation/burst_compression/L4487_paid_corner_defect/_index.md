---
name: theory/models_computation/burst_compression/L4487_paid_corner_defect
title: "A fully paid corner-defect relation"
desc: "A Gaussian factor and one exact residual equation repair a parity obstruction with quadratic height."
tags: []
sources: []
id: L4487
statement: |
  For n>=3 divisible by 3, put M=18n, b=ceil(n/2), c=n-b+1 and d=c+n.
  Take a binary word that is zero except for epsilon_{M+b-2}=1.
  In the notation of L4486 there is a primitive integer vector r supported on
  {c,...,d}, annihilating rows 1,...,n, with r_d odd, zero first-tail excess,
  and norm_infinity(r)<=2^(2n)*9^(2n^2+2n+1)<=R_n=9^(n^2+1)*2^(16n^2).
  The formula in the proof constructs r with every denominator retained.
status: proved
tier: 0
depends_on: ["L4486"]
created: 2026-10-28T08:15:24Z
updated: 2026-10-28T08:15:24Z
---

# A fully paid corner-defect relation

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4487_paid_corner_defect/_proof|_proof]]: A Gaussian factor and one exact residual equation repair a parity obstruction with quadratic height.

***

**Statement.** For n>=3 divisible by 3, put M=18n, b=ceil(n/2), c=n-b+1 and d=c+n. Take a binary word that is zero except for epsilon_{M+b-2}=1. In the notation of L4486 there is a primitive integer vector r supported on {c,...,d}, annihilating rows 1,...,n, with r_d odd, zero first-tail excess, and norm_infinity(r)<=2^(2n)*9^(2n^2+2n+1)<=R_n=9^(n^2+1)*2^(16n^2). The formula in the proof constructs r with every denominator retained.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification.

The [complete argument](_proof.md) states the scope and limitations. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/terminal_blocks/evidence/_index|The exact evidence]] rechecks finite instances; it does not establish a cofinal supplier.

## Roadmap

The specified one-defect construction is complete. [[theory/models_computation/burst_compression/L4488_smallest_support_price/_index|Growing packets defeat a uniform bound on the same smallest support]]; joint saturation after adding coordinates repairs the retained packet instance.
