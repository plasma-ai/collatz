---
name: theory/models_computation/burst_compression/L4483_automatic_first_tail_dominance
title: "Small polynomial coefficients do not force first-tail dominance"
desc: "A Gaussian family in the degree-square budget has two tied leading terms even though their sum gives a nonzero remainder."
tags: []
sources: []
id: L4483
statement: |
  For every n>=25 and infinite binary word, put M=18n, L=n^2,
  q=8/9, u_h=h*(h-1)/2+C_{M+h}-C_M and T=54n+7.
  For every nonzero integral polynomial vector R with R_0=0,
  component degrees at most L, coefficient height at most 2^(n+1),
  and sum_k R_k(Y)*Y^u_{i-k}=0 for 1<=i<=n, set r=9^L R(q).
  If m_{n+1}=sum_k r_k*q^u_{n+1-k} is nonzero and c=min_k v_2(r_k),
  then v_2(m_{n+1})<c+T.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:44:11Z
---

# Small polynomial coefficients do not force first-tail dominance

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4483_automatic_first_tail_dominance/_refutation|_refutation]]: A Gaussian family in the degree-square budget has two tied leading terms even though their sum gives a nonzero remainder.

***

**Statement.** For every n>=25 and infinite binary word, put M=18n, L=n^2, q=8/9, u_h=h*(h-1)/2+C_{M+h}-C_M and T=54n+7. For every nonzero integral polynomial vector R with R_0=0, component degrees at most L, coefficient height at most 2^(n+1), and sum_k R_k(Y)*Y^u_{i-k}=0 for 1<=i<=n, set r=9^L R(q). If m_{n+1}=sum_k r_k*q^u_{n+1-k} is nonzero and c=min_k v_2(r_k), then v_2(m_{n+1})<c+T.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification.

The [complete argument](_refutation.md) states its hypotheses and limits. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/evidence/_index|Exact replayable evidence]] checks the retained finite witnesses; it does not establish a cofinal supplier.

## Roadmap

[[theory/models_computation/burst_compression/L4482_odd_terminal_supplier/_index|Selecting an odd first tail]] is a sufficient repair; its cofinal price is still open.
