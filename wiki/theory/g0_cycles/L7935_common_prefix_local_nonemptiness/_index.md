---
name: theory/g0_cycles/L7935_common_prefix_local_nonemptiness
desc: "Large ordinary unit pairs need not admit a common dyadic prefix with nontrivial odd core."
tags: []
sources: []
id: L7935
statement: |
  Suppose P,Q are distinct positive integers, both coprime to 3 with odd
  cores greater than one, min(nu_2(P),nu_2(Q))=0, and positive unequal
  heights abs(nu_2(P)-nu_2(Q)) and abs(nu_2(P')-nu_2(Q')). Here
  P'=(3P+2^nu_2(P))/2 and Q'=(3Q+2^nu_2(Q))/2 are integers, also
  coprime to 3 with odd cores greater than one. Then some k>=0 and
  theta in [0,1) give R=2^k floor(P/2^k+theta)=2^k floor(Q/2^k+theta)>0
  with odd core greater than one.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T12:45:56Z
updated: 2026-10-28T12:45:56Z
---

# theory/g0_cycles/L7935_common_prefix_local_nonemptiness

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7935_common_prefix_local_nonemptiness/_refutation|_refutation]]: Arbitrarily close changing-height unit pairs have only pure-power common prefixes.

***

The [family proof](_refutation.md) takes P=2^K-1,Q=2^K+2 for odd K>=5.
It gives changing positive height, arbitrarily large odd cores and relative
gap tending to zero, while every positive common prefix has odd core one.

**Standing.** Author-recorded refutation, tier 0, without independent review.
The pairs are local ordinary paths, not complete exchanged cyclic sources.

**How to verify.** Read the family proof and run the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/interval_prefix/evidence/_index|exact local and shifted-grid checks]].

## Roadmap

Small grid shifts repair this local obstruction, as the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/interval_prefix/_index|detached shifted-grid construction]] explains.
Full unit-source cyclic compatibility remains unproved.
