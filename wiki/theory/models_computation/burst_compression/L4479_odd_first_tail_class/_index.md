---
name: theory/models_computation/burst_compression/L4479_odd_first_tail_class
title: "The first-tail odd class is always inhabited"
desc: "A unit minor gives an integral relation with zero first coordinate and an odd first tail, with no archimedean height bound."
tags: []
sources: []
id: L4479
statement: |
  For n>=2, M>=2n and a binary word on [M-2n,M+n), let
  u_h=h*(h-1)/2+C_{M+h}-C_M and q=8/9, where C is a compatible prefix sum.
  There exists r in Z^(2n+1) with r_0=0, sum_k r_k*q^u_{i-k}=0 for 1<=i<=n,
  and v_2(sum_k r_k*q^u_{n+1-k})=0. Terms with r_0=0 are omitted,
  so the stated local word determines every required exponent.
  No upper bound on the archimedean norm of r is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:44:11Z
---

# The first-tail odd class is always inhabited

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4479_odd_first_tail_class/_proof|_proof]]: A unit minor gives an integral relation with zero first coordinate and an odd first tail, with no archimedean height bound.

***

**Statement.** For n>=2, M>=2n and a binary word on [M-2n,M+n), let u_h=h*(h-1)/2+C_{M+h}-C_M and q=8/9, where C is a compatible prefix sum. There exists r in Z^(2n+1) with r_0=0, sum_k r_k*q^u_{i-k}=0 for 1<=i<=n, and v_2(sum_k r_k*q^u_{n+1-k})=0. Terms with r_0=0 are omitted, so the stated local word determines every required exponent. No upper bound on the archimedean norm of r is asserted.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification.

The [complete argument](_proof.md) states its hypotheses and limits. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/evidence/_index|Exact replayable evidence]] checks the retained finite witnesses; it does not establish a cofinal supplier.

## Roadmap

The missing height is made explicit by [[theory/models_computation/burst_compression/L4482_odd_terminal_supplier/_index|the odd terminal supplier]]. Nonemptiness alone leaves that question open.
