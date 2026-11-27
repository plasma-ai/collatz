---
name: theory/g2_divergence/L10304_proper_schur_factors_miss_full_mass
title: "Bounded proper Schur factors with unbounded complete mass"
desc: "An explicit positive rational polynomial family keeps every proper coordinate Schur factor bounded before and after time elimination while its full Haar determinant grows."
tags: []
sources: []
id: L10304
statement: |
  For L>=1 set P_L(t)=t((8/15)(1+t))^L,
  F_L(s,t)=t^19+sP_L(t), D(s)=1+s and b_L=1+|F_L|^2+|D|^2 on T^2.
  Let C=C_4(u) satisfy C e_j=e_(j+1) for j<3 and C e_3=u e_0,
  and B_L=I+F_L(s,C)^*F_L(s,C)+|D(s)|^2 I.
  For every nonempty proper coordinate set A of size k,
  [(B_L^(-1))_(A,A)]^(-1) <= 9/(1-k/4) I_k <= 36 I_k.
  Let E_(L,p) be its normalized time Gram Schur error at order p>=0.
  Then [(E_(L,p)^(-1))_(A,A)]^(-1) <= 5/(1-k/4) I_k <=20 I_k.
  Nevertheless integral_(s,t) log b_L=(1/4)integral_(s,u)log det B_L
  is at least (L/3)log(76/75)-(log2)/6 and hence tends to infinity.
  Also (1/4)integral_u log det E_(L,p) has this same lower bound for
  every p. The fixed head t^19 and its full head-update identity are retained.
  The family is not a single native Collatz orbit; it refutes only an
  inference from bounds on proper coordinate Schur factors to a bound on
  the complete determinant for general positive polynomial symbols.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:21:11Z
updated: 2026-10-29T00:28:38Z
---

# Bounded proper Schur factors with unbounded complete mass

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10304_proper_schur_factors_miss_full_mass/_proof|_proof]]: An explicit positive rational polynomial family keeps every proper coordinate Schur factor bounded before and after time elimination while its full Haar determinant grows.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or formal verification is asserted.

Read the [argument](_proof.md) for the precise construction and its limits.
This construction bounds the scope of a generic matrix inference. It does not refute the native estimate L10296.

## How to verify

Read the proof and run the [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/evidence/_index|shared exact evidence]].
The finite checks supplement the general proof; they exclude no infinite
ordinary Collatz language.

## Roadmap

The stated result is complete at author scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/_index|joint Schur sketch]] retains the
unresolved original-source cumulative bound and its ordinary-source conditions.
