---
name: theory/models_computation/burst_compression/L4481_same_degree_mod2_lifting
title: "A tagged relation modulo two need not lift at the same degree"
desc: "A three-row exponent matrix has a tagged degree-four kernel over F2 but no nonzero degree-four rational kernel; degree five repairs it."
tags: []
sources: []
id: L4481
statement: |
  For every n>=2, M>=2n, binary word on [M-2n,M+n), and L>=0,
  put u_h=h*(h-1)/2+C_{M+h}-C_M and A_ik(Y)=Y^u_{i-k},
  1<=i<=n, 1<=k<=2n, with R_0=0.
  If A has a polynomial kernel vector over F_2[Y] of degree at most L whose
  tail tag sum_{k:u_{n+1-k}=0}R_k(0) is one, then it has an integral
  polynomial kernel vector of degree at most L whose tail tag is odd.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:44:11Z
---

# A tagged relation modulo two need not lift at the same degree

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4481_same_degree_mod2_lifting/_refutation|_refutation]]: A three-row exponent matrix has a tagged degree-four kernel over F2 but no nonzero degree-four rational kernel; degree five repairs it.

***

**Statement.** For every n>=2, M>=2n, binary word on [M-2n,M+n), and L>=0, put u_h=h*(h-1)/2+C_{M+h}-C_M and A_ik(Y)=Y^u_{i-k}, 1<=i<=n, 1<=k<=2n, with R_0=0. If A has a polynomial kernel vector over F_2[Y] of degree at most L whose tail tag sum_{k:u_{n+1-k}=0}R_k(0) is one, then it has an integral polynomial kernel vector of degree at most L whose tail tag is odd.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification.

The [complete argument](_refutation.md) states its hypotheses and limits. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/evidence/_index|Exact replayable evidence]] checks the retained finite witnesses; it does not establish a cofinal supplier.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/_index|Integral degree padding and exact residual reconstruction]] pass their finite tests. A uniform price remains open.
