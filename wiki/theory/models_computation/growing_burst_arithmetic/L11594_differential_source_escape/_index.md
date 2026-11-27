---
name: theory/models_computation/growing_burst_arithmetic/L11594_differential_source_escape
title: "L11594: Differential escape from the source annihilator"
desc: "L11594: Differential escape from the source annihilator."
tags: []
sources: []
id: "L11594"
statement: "Let p>q>=2 be coprime integers, beta=q/p, c a nonzero integer and y_0 rational. Let E be an integer polynomial and M>=1. Suppose integer pairs (A_i,P_i), i=1,2, have degrees at most N, A_i*E-P_i=0 modulo X^M and p*y_0*A_i(beta)+c*P_i(beta)=0. Set W=A_1*P_2-A_2*P_1, C=A_1'*A_2-A_1*A_2' and D=P_1'*A_2-P_2'*A_1. Then W=X^M*(pX-q)*R with R in Z[X], C*E-D=0 modulo X^(M-1), and p*y_0*C(beta)+c*D(beta)=-c*p*beta^M*R(beta). In particular a simple root of W at beta yields a nonzero source value. More generally, for any collection of such pairs and integer multipliers mu_i of degree at most s with sum mu_i*A_i=0, the pair (sum mu_i*A_i',sum mu_i*P_i') has precision M-1 and source value c*p*beta^M*R(beta), where sum mu_i*P_i=X^M*(pX-q)*R. A nonzero value requires N+s>=M+1; this charges multiplier degree, not final degree after cancellation."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T02:55:57Z"
updated: 2026-10-29T03:01:01Z
---

# L11594: Differential escape from the source annihilator

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11594_differential_source_escape/_proof|_proof]]: Complete author argument for differential escape from the source annihilator.

***

Let p>q>=2 be coprime integers, beta=q/p, c a nonzero integer and y_0 rational. Let E be an integer polynomial and M>=1. Suppose integer pairs (A_i,P_i), i=1,2, have degrees at most N, A_i*E-P_i=0 modulo X^M and p*y_0*A_i(beta)+c*P_i(beta)=0. Set W=A_1*P_2-A_2*P_1, C=A_1'*A_2-A_1*A_2' and D=P_1'*A_2-P_2'*A_1. Then W=X^M*(pX-q)*R with R in Z[X], C*E-D=0 modulo X^(M-1), and p*y_0*C(beta)+c*D(beta)=-c*p*beta^M*R(beta). In particular a simple root of W at beta yields a nonzero source value. More generally, for any collection of such pairs and integer multipliers mu_i of degree at most s with sum mu_i*A_i=0, the pair (sum mu_i*A_i',sum mu_i*P_i') has precision M-1 and source value c*p*beta^M*R(beta), where sum mu_i*P_i=X^M*(pX-q)*R. A nonzero value requires N+s>=M+1; this charges multiplier degree, not final degree after cancellation.

Author-recorded, tier 0. The [[theory/models_computation/growing_burst_arithmetic/L11594_differential_source_escape/_proof|complete argument]] has no independent review or Lean warrant.

## How to verify

Read the proof and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/_index|exact finite evidence with its declared domain]]. Numerical tests support only their stated finite claims.

## Roadmap

This result is complete at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/_index|source-conditioned construction]] retains the open primitive height and native Gamma-price estimates.
