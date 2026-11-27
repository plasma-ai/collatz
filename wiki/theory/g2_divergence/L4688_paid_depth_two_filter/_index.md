---
name: theory/g2_divergence/L4688_paid_depth_two_filter
title: An originally paid two-state depth-two filter
desc: A fixed positive original source transfers divergence and has full output depth at most twelve on the complete depth-two language.
tags: []
sources: []
id: L4688
statement: |
  For T(n)=(3n+1)/2 on odd n and n/2 on even n, put d(n)=v2(n+1), J(n)=(n+1)^9/2^(8d(n)), and D(n)=sup_{s>=0}(3d(T^s n)-2s). If a positive odd integer n has every maximal odd run of length two and every maximal even run of length one or two, and its orbit diverges, then there is a fixed positive original m with J(m)<J(n) whose orbit diverges and has liminf_t D(T^t m)<infinity. When n begins 1100, m=(n-1)/2 has T^3(m)=T^4(n). Otherwise m=(15n-5)/16 has D(T^t m)<=12 for every t>=0. No existence of an ordinary infinite realization of the language is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:50:46Z
updated: 2026-10-28T04:50:46Z
---

# An originally paid two-state depth-two filter

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4688_paid_depth_two_filter/_proof|_proof]]: Original payment, complete chart guards, every short-gap transition and whole-future output control.

[[theory/g2_divergence/L4688_paid_depth_two_filter/evidence/_index|evidence/]]: Reconstruct fixed originals, full chart guards, complete depth certificates, mixed-bank excesses and bounded search domains.

***

The statement and [proof](_proof.md) are author-recorded, tier 0.
No independent review or Lean verification is asserted. The whole L528
original-source supplier remains open.

**Conventions.** T(z)=(3z+1)/2 for odd z and z/2 for even z,
d(z)=v2(z+1), J9(z)=(z+1)^9/2^(8d(z)), and
D(z)=sup_(s>=0)(3d(T^s z)-2s). Odd counts refer to literal shortcut
steps. Divergence means T^t(z) tends to infinity; H2 here means
liminf_t D(T^t z)<infinity.

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter distinguishes actual positive orbits from prescribed parity words]].

## How to verify

Read the proof, including its complete original guards and scope.
[[theory/g2_divergence/L4688_paid_depth_two_filter/evidence/_index|Shared exact evidence checks the fixed originals, word identities, full-depth certificates and native controls]].

## Roadmap

The stated result is complete at author standing.
[[research/g2_original_source_carry/paid_excursion_filters|Original-price acquisition and arbitrary-H2 continuation remain separate open links]].
