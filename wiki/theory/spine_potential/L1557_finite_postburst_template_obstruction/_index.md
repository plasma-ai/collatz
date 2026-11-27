---
name: theory/spine_potential/L1557_finite_postburst_template_obstruction
desc: No finite collection of fixed suffix templates or fixed full word pairs supplies strict proper-height joins for every Mersenne source.
tags: []
sources: []
id: L1557
statement: |
  Define T and J as in n+1=2^d q, J(n)=2^d q^9, for the shortcut
  3x+1 map. For any finite collection of templates (u,v,c,b), with
  u,v fixed finite parity words, c an integer and b positive odd,
  consider at n_D=2^D-1 the proposed positive donor
  m_D=2^(D-c)b-1 and literal common-future words 1^D u and
  1^(D-c) v, only when D-c>=0 and J(m_D)<J(n_D).
  For all sufficiently large k, no template in the collection
  is applicable at D=2^k-1. Moreover, any finite collection of fixed full word
  pairs (w,v), allowing the donor to be the unique affine solution
  of F_v(m)=F_w(n_D), gives strict J descent for only finitely many D.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T10:20:00Z
updated: 2026-10-27T10:37:35Z
---

# theory/spine_potential/L1557_finite_postburst_template_obstruction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1557_finite_postburst_template_obstruction/_proof|_proof]]: Affine coefficient comparison and the long zero block after a Mersenne burst force every fixed template to miss large reset exponents.

***

The [proof](_proof.md) separates two declared template classes. It
allows the initial odd burst to grow without bound in the first class.
It does not restrict arbitrary source-dependent suffixes or centres.

## Verification

Author-recorded, tier 0. The infinite obstruction follows from coefficient
comparison and an elementary valuation identity. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/evidence/_index|exact finite evidence]]
enumerates all 131071 words of length at most 16 as a check on the carry
classification and tests the first variable-length repair. No finite
experiment is used to infer the infinite statement.

## Roadmap

The stated classes are excluded. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/_index|remaining construction]]
must choose unbounded suffix or centre data and prove actual-source
coverage; a larger fixed catalogue does not discharge that obligation.
