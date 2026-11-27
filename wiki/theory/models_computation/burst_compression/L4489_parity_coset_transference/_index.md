---
name: theory/models_computation/burst_compression/L4489_parity_coset_transference
title: "Transference for a specified parity coset"
desc: "A short odd lattice vector and the shortest representative of its twisted dual coset have reciprocal prices up to an explicit rank factor."
tags: []
sources: []
id: L4489
statement: |
  Let Lambda be a rank-b Euclidean lattice, b>=1, and psi:Lambda->Z/2Z
  a nonzero homomorphism. In span_R(Lambda), let
  D_psi={y:2<y,r> is an integer congruent to psi(r) modulo 2 for every r in Lambda},
  mu_psi=min_{y in D_psi}norm_2(y), and
  rho_psi=min_{r in Lambda,psi(r)=1}norm_2(r).
  Then 1/2<=rho_psi*mu_psi<=2^(b/2-1).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:15:24Z
updated: 2026-10-28T08:15:24Z
---

# Transference for a specified parity coset

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4489_parity_coset_transference/_proof|_proof]]: A short odd lattice vector and the shortest representative of its twisted dual coset have reciprocal prices up to an explicit rank factor.

***

**Statement.** Let Lambda be a rank-b Euclidean lattice, b>=1, and psi:Lambda->Z/2Z a nonzero homomorphism. In span_R(Lambda), let D_psi={y:2<y,r> is an integer congruent to psi(r) modulo 2 for every r in Lambda}, mu_psi=min_{y in D_psi}norm_2(y), and rho_psi=min_{r in Lambda,psi(r)=1}norm_2(r). Then 1/2<=rho_psi*mu_psi<=2^(b/2-1).

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification.

The [complete argument](_proof.md) states the scope and limitations. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/terminal_blocks/evidence/_index|The exact evidence]] rechecks finite instances; it does not establish a cofinal supplier.

## Roadmap

The geometric inequality is complete. [[theory/models_computation/burst_compression/L4490_cofinal_dual_parity_price/_index|Its application needs an arithmetic lower bound for one terminal dual coset]], which the inequality itself does not supply.
