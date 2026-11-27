---
name: theory/g2_divergence/L4690_mixed_excursion_bank_excess
title: Positive carry excess for four paid sources after mixed excursions
desc: A common forty-five-letter input head gives four fixed paid comparisons strictly positive carry excess over every subsequent sparse-gap continuation.
tags: []
sources: []
id: L4690
statement: |
  Use the positive shortcut map T, I=110, W_r=I^r0 and U(r,e)=I^r1^e0.
  Let a positive integer n begin H=U(6,3)U(6,4) and then an infinite
  concatenation of W_r with r>=6. For (k,p)=(4,13),(10,631),(10,835),(4,15),
  retain the fixed original m=p(n+5)/2^k-5. All four sources are positive
  and J9-cheaper than n. Put A=(p/2^k)3^(O_m(45)-O_n(45)), where O_z(s)
  counts odd steps in the first s steps from z. At the cut after H write
  x_t=T^(45+t)n, y_t=T^(45+t)m, P_x(t)=3^(O_x(t))/2^t and similarly P_y,
  counting from that cut, so P_x(0)=P_y(0)=1. Set a_t=A P_y(t)/P_x(t)
  and b_t=y_t+1-a_t(x_t+1). For all t at least respectively 14,8,8,14,
  b_t/P_y(t) is at least respectively 1053687808/64377,
  213438976/46930833, 312060928/46930833, 2327838949376/102637731771,
  all strictly positive. Hence none reaches a state with negative b at
  or after its threshold on this continuation. No failure of source H2
  or of the entire J9 bank is claimed.
status: proved
tier: 0
depends_on: [L4687]
created: 2026-10-28T04:50:46Z
updated: 2026-10-28T04:50:46Z
---

# Positive carry excess for four paid sources after mixed excursions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4690_mixed_excursion_bank_excess/_proof|_proof]]: Four exact original pairs and complete future positive-excess certificates.

***

The statement and [proof](_proof.md) are author-recorded, tier 0.
No independent review or Lean verification is asserted. The whole L528
original-source supplier remains open.

**Conventions.** T(z)=(3z+1)/2 for odd z and z/2 for even z,
d(z)=v2(z+1), J9(z)=(z+1)^9/2^(8d(z)), and
D(z)=sup_(s>=0)(3d(T^s z)-2s). Odd counts refer to literal shortcut
steps. Divergence means T^t(z) tends to infinity; H2 here means
liminf_t D(T^t z)<infinity.

**Dependency role.** [[theory/g2_divergence/L4687_sparse_gap_positive_excess/_proof|The sparse-gap proof supplies the complete future input-deposit bound C6]].

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter distinguishes actual positive orbits from prescribed parity words]].

## How to verify

Read the proof, including its complete original guards and scope.
[[theory/g2_divergence/L4688_paid_depth_two_filter/evidence/_index|Shared exact evidence checks the fixed originals, word identities, full-depth certificates and native controls]].

## Roadmap

The stated result is complete at author standing.
[[research/g2_original_source_carry/paid_excursion_filters|Original-price acquisition and arbitrary-H2 continuation remain separate open links]].
