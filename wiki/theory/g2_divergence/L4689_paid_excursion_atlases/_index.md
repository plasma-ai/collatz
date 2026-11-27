---
name: theory/g2_divergence/L4689_paid_excursion_atlases
title: Originally paid graph filters through separated depth excursions
desc: An exact variable-depth reset yields three fixed-source finite graphs with full output depth bounds twelve, fifteen and thirty.
tags: []
sources: []
id: L4689
statement: |
  Use the positive shortcut map T, d(n)=v2(n+1), J(n)=(n+1)^9/2^(8d(n)), D(n)=sup_{s>=0}(3d(T^s n)-2s), I=110 and U(r,e)=I^r 1^e 0. For each of the three triples (k,p,e)=(4,13,3),(10,631,4),(10,835,5), suppose a positive integer n has an infinite concatenation of U(r,j), where every r>=6 and every j belongs to {0,e}. The single original m=p(n+5)/2^k-5 is a positive integer with J(m)<J(n). Its whole output odd runs have length at most 4,5,10 respectively, so D(T^t m)<=12,15,30 respectively for every t>=0. If n diverges then m diverges. The three language conclusions are separate; their union is not claimed.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:50:46Z
updated: 2026-10-28T04:50:46Z
---

# Originally paid graph filters through separated depth excursions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4689_paid_excursion_atlases/_proof|_proof]]: The variable-depth reset, its complete arithmetic guards and three finite-state continuation proofs.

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
