---
name: theory/models_computation/burst_compression/L4469_bounded_order_pade_barrier
title: "Bounded local Pad\u00e9 orders lose the saving"
desc: "A surviving ternary denominator defeats every fixed finite choice of normalized bounded-order forms, even after the evaluated gcd."
tags: []
sources: []
id: L4469
statement: |
  Put q=8/9, z=128/243, C_j=sum_{i<j} epsilon_i for binary epsilon,
  and F_epsilon(X)=sum_{j>=0} q^(j*(j-1)/2+C_j)*X^j.
  Fix N. At numerator degree M and denominator degree n<=N, use the unique
  solution of the nonsingular normalized local Padé system, or a fixed finite
  set of solutions for each local pattern, with Q(0)=1. Set P=[QF]_degree<=M.
  For the primitive pair A/B=P(z)/Q(z), as M tends to infinity,
  log2(max(abs(A),abs(B))) >= log2(3)*M^2-O_N(M), whereas
  v2(B*F_epsilon(z)-A)=3*M^2/2+O_N(M).
  The constants may depend on the finite chosen solutions. Thus these choices
  cannot give an unbounded two-adic valuation-minus-height saving.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:58:32Z
updated: 2026-10-27T21:05:44Z
---

# Bounded local Padé orders lose the saving

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4469_bounded_order_pade_barrier/_proof|_proof]]: A surviving ternary denominator defeats every fixed finite choice of normalized bounded-order forms, even after the evaluated gcd.

***

**Statement.** Put q=8/9, z=128/243, C_j=sum_{i<j} epsilon_i for binary epsilon,
and F_epsilon(X)=sum_{j>=0} q^(j*(j-1)/2+C_j)*X^j.
Fix N. At numerator degree M and denominator degree n<=N, use the unique
solution of the nonsingular normalized local Padé system, or a fixed finite
set of solutions for each local pattern, with Q(0)=1. Set P=[QF]_degree<=M.
For the primitive pair A/B=P(z)/Q(z), as M tends to infinity,
log2(max(abs(A),abs(B))) >= log2(3)*M^2-O_N(M), whereas
v2(B*F_epsilon(z)-A)=3*M^2/2+O_N(M).
The constants may depend on the finite chosen solutions. Thus these choices
cannot give an unbounded two-adic valuation-minus-height saving.

**Current verification record.** Author-recorded, tier 0. The
[[theory/models_computation/burst_compression/L4469_bounded_order_pade_barrier/_proof|complete argument]] has no independent review or formal verification.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/evidence/_index|exact arithmetic checks]] retain
the full denominators, primitive gcds, actual source costs and cycle controls.
They test finite instances and do not verify the infinite proof independently.

## Roadmap

The stated result has no unresolved step in the author argument. Its scope
and the open implications toward L4465 and L528 are distinguished in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/_index|whole proof sketch]].
