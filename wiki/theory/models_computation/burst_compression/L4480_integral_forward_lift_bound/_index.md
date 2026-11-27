---
name: theory/models_computation/burst_compression/L4480_integral_forward_lift_bound
title: "Uniform coefficient height for integral forward elimination"
desc: "The formal unit recurrence has a uniform exponential coefficient bound; its terminal map retains every nonunit constraint."
tags: []
sources: []
id: L4480
statement: |
  For n>=2, M>=2n and a binary word on [M-2n,M+n), define
  u_h=h*(h-1)/2+C_{M+h}-C_M and A_ik(Y)=Y^u_{i-k}, 1<=i<=n, 1<=k<=2n.
  Let [a,b] be the interval where u_h=0, select pivot columns k_j=j-a,
  1<=j<=n, and write B,D for the pivot and remaining blocks of A.
  If the free vector f has integral polynomial components of degree at most L>=0
  and coefficient height at most H>=1, then y=-B^(-1)Df has integral formal power-series components
  and |[Y^ell]y_j|<=H*2^(4ell+n+6) for every ell>=0.
  Let R^[L] have free coordinates f, pivot coordinates truncated y, and R_0=0.
  Its coefficient height is at most H*2^(4L+n+6).
  Define Psi_L(f) as the coefficients of A R^[L] above degree L.
  Then A R^[L]=0 if and only if Psi_L(f)=0, and every exact degree-at-most-L
  integral relation with R_0=0 arises this way.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:44:11Z
---

# Uniform coefficient height for integral forward elimination

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4480_integral_forward_lift_bound/_proof|_proof]]: The formal unit recurrence has a uniform exponential coefficient bound; its terminal map retains every nonunit constraint.

***

**Statement.** For n>=2, M>=2n and a binary word on [M-2n,M+n), define u_h=h*(h-1)/2+C_{M+h}-C_M and A_ik(Y)=Y^u_{i-k}, 1<=i<=n, 1<=k<=2n. Let [a,b] be the interval where u_h=0, select pivot columns k_j=j-a, 1<=j<=n, and write B,D for the pivot and remaining blocks of A. If the free vector f has integral polynomial components of degree at most L>=0 and coefficient height at most H>=1, then y=-B^(-1)Df has integral formal power-series components and |[Y^ell]y_j|<=H*2^(4ell+n+6) for every ell>=0. Let R^[L] have free coordinates f, pivot coordinates truncated y, and R_0=0. Its coefficient height is at most H*2^(4L+n+6). Define Psi_L(f) as the coefficients of A R^[L] above degree L. Then A R^[L]=0 if and only if Psi_L(f)=0, and every exact degree-at-most-L integral relation with R_0=0 arises this way.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification.

The [complete argument](_proof.md) states its hypotheses and limits. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/evidence/_index|Exact replayable evidence]] checks the retained finite witnesses; it does not establish a cofinal supplier.

## Roadmap

The forward stage is proved at author level. [[theory/models_computation/burst_compression/L4482_odd_terminal_supplier/_index|The cofinal height of an odd terminal class]] remains open.
