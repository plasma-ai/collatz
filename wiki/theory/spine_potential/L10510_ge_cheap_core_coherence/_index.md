---
name: theory/spine_potential/L10510_ge_cheap_core_coherence
title: "A proposed formal coherence inference from cheap equal source values"
desc: "Two cheap primitive coprime formal pairs on one positive finite source share their virtual source but have a nonzero Wronskian with a simple rational root."
tags: []
sources: []
id: L10510
statement: |
  Use the pencil notation of L10506, rho=243/128, sigma=128/243,
  and E(P)=max(sum positive coefficients, minus sum negative coefficients).
  For every positive ordinary coset-106 source realizing a binary word
  of length d+s, suppose P_1,P_2 in K_(d,s) satisfy N_i!=0,
  sum_j c_(i,j)y_j=0, and
  (y_0+1)|P_i(rho)|+sigma^s E(P_i)<128^s for i=1,2.
  Then B_1 A_2-B_2 A_1 is the zero polynomial.
status: refuted
tier: 0
depends_on: [L10506]
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T23:02:19Z
---

# A proposed formal coherence inference from cheap equal source values

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10510_ge_cheap_core_coherence/_refutation|_refutation]]: Two cheap primitive coprime formal pairs on one positive finite source share their virtual source but have a nonzero Wronskian with a simple rational root.

***

**Standing.** Author-recorded, tier 0. The [refutation](_refutation.md)
has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/short_forms|source-conditioned selection argument]]
explains the role and limits of this result in GE_bin, which remains open.

## Roadmap

The local coherence inference is false. A quantitative rigidity statement for one fixed infinite source would require additional hypotheses and remains open.

## How to verify

Read the statement and its refutation. The
[[research/spine_potential/ge_bin_source_forms/evidence/_index|shared exact evidence]]
checks retained finite witnesses and algebra, not the infinite exclusion.
From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
