---
name: theory/models_computation/burst_compression/L4499_corner_paid_frame
title: "A paid integral frame for a single corner defect"
desc: "A paid integral frame for a single corner defect."
tags: []
sources: []
id: L4499
statement: |
  For every n>=2, let the binary window be 10...0 of length 3n-1 in A(Y)_{ik}=Y^(binom(i-k,2)+C_(M+i-k)-C_M), rows 1..n and columns 0..2n. The explicit Gaussian correction in the proof gives n+1 integral polynomial relations of degree at most (3n^2-n)/2-1 and coefficient height at most 2^(2n-2)+2^(n-1), with unimodular free constant matrix and independent values at 8/9. Clearing the full degree denominator gives each vector height below 2^(8n^2)<R_n.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:52:15Z
---

# A paid integral frame for a single corner defect

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4499_corner_paid_frame/_proof|_proof]]: Gaussian cancellation and a cardinal correction keep the degree and every coefficient cost quadratic.

***

**Statement.** For every n>=2, let the binary window be 10...0 of length 3n-1 in A(Y)_{ik}=Y^(binom(i-k,2)+C_(M+i-k)-C_M), rows 1..n and columns 0..2n. The explicit Gaussian correction in the proof gives n+1 integral polynomial relations of degree at most (3n^2-n)/2-1 and coefficient height at most 2^(2n-2)+2^(n-1), with unimodular free constant matrix and independent values at 8/9. Clearing the full degree denominator gives each vector height below 2^(8n^2)<R_n.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification is claimed.

The conclusion supplies a complete algebraic frame for this window family. It is not an all-word supplier or a newly excluded orbit class: cofinal corner windows already contain the constant windows used by L4475.

**Evidence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/evidence/_index|The checker evaluates the closed formula, original equations, constant determinant and complete price]].

## Roadmap

The stated formula and price are closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/selection|Extending the integral selector to arbitrary binary windows remains open]].
