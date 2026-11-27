---
name: theory/models_computation/growing_burst_arithmetic/L11595_full_source_zero_module
title: "L11595: The complete source-zero polynomial module"
desc: "L11595: The complete source-zero polynomial module."
tags: []
sources: []
id: "L11595"
statement: "Let p>q>=2 be coprime integers, c a nonzero integer, M>=1, beta=q/p and E_M=sum_(j<M)e_j X^j with integer digits. Suppose q^M*y_M=p^M*y_0+c*sum_(j<M)e_j*p^(M-1-j)*q^j with integer y_0,y_M. The Q[X]-module of pairs (A,P) satisfying A*E_M-P=0 modulo X^M and p*y_0*A(beta)+c*P(beta)=0 has basis U=(c,c*E_M-p*y_M*X^M), V=(0,(pX-q)*X^M). Its determinant is c*X^M*(pX-q). Any unimodular polynomial row reduction to distinct leading positions has pivot degrees delta_0+delta_1=M+1. Division by that basis leaves a remainder with component j of degree below delta_j, preserves its source value, and preserves every input approximation precision at most M. For a nonzero remainder, clearing the least common denominator D of both remainder components and dividing their full integer coefficient content g multiplies the source value by D/g. None of these statements bounds the primitive remainder height."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T02:55:57Z"
updated: 2026-10-29T03:01:01Z
---

# L11595: The complete source-zero polynomial module

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11595_full_source_zero_module/_proof|_proof]]: Complete author argument for the complete source-zero polynomial module.

***

Let p>q>=2 be coprime integers, c a nonzero integer, M>=1, beta=q/p and E_M=sum_(j<M)e_j X^j with integer digits. Suppose q^M*y_M=p^M*y_0+c*sum_(j<M)e_j*p^(M-1-j)*q^j with integer y_0,y_M. The Q[X]-module of pairs (A,P) satisfying A*E_M-P=0 modulo X^M and p*y_0*A(beta)+c*P(beta)=0 has basis U=(c,c*E_M-p*y_M*X^M), V=(0,(pX-q)*X^M). Its determinant is c*X^M*(pX-q). Any unimodular polynomial row reduction to distinct leading positions has pivot degrees delta_0+delta_1=M+1. Division by that basis leaves a remainder with component j of degree below delta_j, preserves its source value, and preserves every input approximation precision at most M. For a nonzero remainder, clearing the least common denominator D of both remainder components and dividing their full integer coefficient content g multiplies the source value by D/g. None of these statements bounds the primitive remainder height.

Author-recorded, tier 0. The [[theory/models_computation/growing_burst_arithmetic/L11595_full_source_zero_module/_proof|complete argument]] has no independent review or Lean warrant.

## How to verify

Read the proof and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/_index|exact finite evidence with its declared domain]]. Numerical tests support only their stated finite claims.

## Roadmap

This result is complete at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/_index|source-conditioned construction]] retains the open primitive height and native Gamma-price estimates.
