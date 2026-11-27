---
name: theory/g1_tower/L3727_ternary_graph_mass_cascade
title: Ternary conditional mass of the original graph
desc: Exact root averages telescope logarithmic graph mass, retain the cubic phase, and give rational lower certificates for each conditional deficit.
tags: []
sources: []
id: L3727
statement: |
  Let F=sum_(t<N)s^t u^x_t for N>=1 distinct integers x_t, on two
  normalized circles. Set V_k=average_(zeta^(3^k)=1)(1+|F(s,zeta u)|^2)
  and delta_k=integral log V_(k+1)-integral log V_k. If K is large
  enough that no nonzero x_i-x_j is divisible by 3^K, then delta_k>=0
  and integral log(1+|F|^2)=log(N+1)-sum_(k<K)delta_k. Writing
  V_k=A+C+conjugate(C), A=V_(k+1), with C the terms whose spatial
  exponent divided by 3^k is 1 modulo 3, put
  P=1-3|C/A|^2+2 Re((C/A)^3) and Z=1-P. Then 0<P<=1,
  delta_k=(1/3)sum_(j>=1)integral Z^j/j, and
  delta_k>=(8/9)B^3/D^2 for B=integral|C|^2, D=integral|C|^2 A.
  Also delta_k>=U0^4/(3U1^3), where U=3A|C|^2-2 Re C^3,
  U0=integral U and U1=integral UA. A zero numerator gives bound zero.
  Time outer factors give a time-Hardy multiplier H with integral
  log|H(0,u)|=0 and complete energy exp(integral log(1+|F|^2)).
  Spatial analyticity or bidisk origin normalization is not asserted.
status: proved
tier: 0
depends_on: [L3721]
created: 2026-10-27T22:37:05Z
updated: 2026-10-27T22:37:05Z
---

# Ternary conditional mass of the original graph

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3727_ternary_graph_mass_cascade/_proof|_proof]]: Conditional Jensen, a cubic phase product and weighted convexity prove the exact cascade and its complete-energy normalization.

[[theory/g1_tower/L3727_ternary_graph_mass_cascade/evidence/_index|evidence/]]: Exact signed ternary coefficients, complete residual products and timed additive counts replay fixed-source returns and the late staircase witness.

[[theory/g1_tower/L3727_ternary_graph_mass_cascade/source_tests|source_tests]]: Exact complete-return certificates, original bidisk residual schedules and a late same-source additive witness delimit the missing cumulative estimate.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
conditional identities, the two certificates and the exact normalization
class. No independent verification is recorded.

Every residue fibre contains the actual time and spatial phases of the
entire prefix. On a shortcut orbit, shallow runs and all return endpoints
remain present. The construction applies to other finite integer graphs
as well; an upper estimate using the ternary orbit rule is still needed.

The [source tests](source_tests.md) retain exact certificates, full bidisk
residual repairs, a stronger fourth-moment necessity and one late
ordinary-source witness. The [evidence](evidence/_index.md) recomputes
their coefficients and rational energies. Numerical quadrature is not used.

## Roadmap

The finite identities are closed. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/ternary_cascade|same-source cascade sketch]]
needs a cofinal total deficit at least log(N+1)-C(n) on an H1 orbit.
The [[theory/g1_tower/L3728_growing_cascade_order/_index|growing-order control]]
shows why fixed Taylor depth cannot be substituted for that estimate.
