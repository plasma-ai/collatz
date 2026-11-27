---
name: theory/models_computation/growing_burst_arithmetic/L11596_finite_differential_compression_obstruction
title: "L11596: A finite obstruction to constant differential compression"
desc: "L11596: A finite obstruction to constant differential compression."
tags: []
sources: []
id: "L11596"
statement: "For each (p,q,N) in {(9,8,48),(243,128,48),(2187,2048,48),(9,8,80)}, let y_0=1, y_(j+1)=ceil(p*y_j/q), e_j=q*y_(j+1)-p*y_j, M=N+1+floor(3N/4), beta=q/p and E_M=sum_(j<M)e_j X^j. Let V_0 be the Q-vector space of pairs (A,P) of degrees at most N satisfying A*E_M-P=0 modulo X^M and p*A(beta)+P(beta)=0. Let D be the rational span of all pairs (A_1'*A_2-A_1*A_2',P_1'*A_2-P_2'*A_1) from V_0. For the three N=48 inputs, dim V_0=12, dim D=38, and the minimum degree max(deg C,deg D) of a nonzero pair, and of a source-nonzero pair, in this differential span is 76. For the N=80 input these four numbers are 20,70,124,124. In particular the differential span has zero intersection with degree-at-most-N pairs. This is a finite statement about constant rational combinations, not polynomial-multiplier compression or an asymptotic assertion."
status: "proved"
tier: 0
depends_on: ["L11594"]
created: "2026-10-29T02:55:57Z"
updated: 2026-10-29T03:01:49Z
---

# L11596: A finite obstruction to constant differential compression

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11596_finite_differential_compression_obstruction/_proof|_proof]]: Complete author argument for a finite obstruction to constant differential compression.

***

For each (p,q,N) in {(9,8,48),(243,128,48),(2187,2048,48),(9,8,80)}, let y_0=1, y_(j+1)=ceil(p*y_j/q), e_j=q*y_(j+1)-p*y_j, M=N+1+floor(3N/4), beta=q/p and E_M=sum_(j<M)e_j X^j. Let V_0 be the Q-vector space of pairs (A,P) of degrees at most N satisfying A*E_M-P=0 modulo X^M and p*A(beta)+P(beta)=0. Let D be the rational span of all pairs (A_1'*A_2-A_1*A_2',P_1'*A_2-P_2'*A_1) from V_0. For the three N=48 inputs, dim V_0=12, dim D=38, and the minimum degree max(deg C,deg D) of a nonzero pair, and of a source-nonzero pair, in this differential span is 76. For the N=80 input these four numbers are 20,70,124,124. In particular the differential span has zero intersection with degree-at-most-N pairs. This is a finite statement about constant rational combinations, not polynomial-multiplier compression or an asymptotic assertion.

Author-recorded, tier 0. The [[theory/models_computation/growing_burst_arithmetic/L11596_finite_differential_compression_obstruction/_proof|complete argument]] has no independent review or Lean warrant.

## How to verify

Dependency role: [[theory/models_computation/growing_burst_arithmetic/L11594_differential_source_escape/_index|L11594 supplies the differential construction whose entire finite span is examined]].

Read the proof and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/_index|exact finite evidence with its declared domain]]. Numerical tests support only their stated finite claims.

## Roadmap

This result is complete at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/_index|source-conditioned construction]] retains the open primitive height and native Gamma-price estimates.
