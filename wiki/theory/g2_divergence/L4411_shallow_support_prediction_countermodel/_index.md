---
name: theory/g2_divergence/L4411_shallow_support_prediction_countermodel
title: Shallow integer supports do not control the prediction fraction
desc: One explicit distinct positive integer tape has a fixed initial value, H2(1), the ternary height bound, and vanishing graph-projection fractions; it fails the shortcut forcing at its first step.
tags: []
sources: []
id: L4411
statement: |
  There exists one sequence of distinct positive integers x_t, with x_0=201
  and x_t tending to infinity, such that x_(t+1)+1<=(3/2)(x_t+1),
  every depth d_t=v_2(x_t+1) is at most one, and cofinally many indices
  k satisfy d_(k+h)<=d_k+floor(2h/3) for every h>=0 with d_k=1.
  For F_N=sum_(t<N)s^t*u^(x_t), M_N=integral_(T^2)log(1+|F_N|^2),
  and E_N=inf_{h in H^2(D^2),h(0,0)=1}(||h||^2+||F_N h||^2), there are such cofinal
  pd cut indices N along which E_N/exp(M_N) tends to infinity and the
  phase-corrected origin exp(M_N/2)/E_N tends to zero. This sequence
  is not a shortcut Collatz orbit: its first successor is 269 whereas
  T(201)=302. Thus the stated support properties without the exact
  transfer identity do not give a uniform prediction-fraction bound.
status: proved
tier: 0
depends_on: [L4408]
created: 2026-10-26T22:20:00Z
updated: 2026-10-26T22:36:25Z
---

# Shallow integer supports do not control the prediction fraction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4411_shallow_support_prediction_countermodel/_proof|_proof]]: Disjoint even blocks and sparse odd ascents retain shallow depths and the ternary height bound while forcing an unbounded excess prediction cost.

***

**Standing.** Author-recorded construction and proof, tier 0.
This is a single infinite non-orbit tape. It neither proves
divergence of a Collatz orbit nor refutes L528.

**Dependency role.** [[theory/g2_divergence/L4408_phase_corrected_graph_projection/_index|L4408
identifies exp(M_N)/E_N and exp(M_N/2)/E_N as the constructed
projection fraction and origin]]. The [proof](_proof.md)
constructs the tape and bounds those quantities by exact
descending-block comparisons.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/graph_projection|source-dependent
research sketch]] retains the one hypothesis missing here:
the exact shortcut forcing at every time. The 27/32 support
margin, positive integrality, distinctness, and full literal
shallow projectors all hold in this countermodel.

**How to verify.** Read the infinite construction and estimates.
The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/_index|exact
compressed replay]] checks initial stages without expanding
their long blocks. Its finite checks do not replace the proof
that every subsequent stage exists.

## Roadmap

The support-only implication is refuted by the stated construction.
An estimate using the exact original-source transfer remains open.
