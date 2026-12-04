---
name: theory/spine_potential/L10511_ge_thin_wrong_sign_images
title: "A determinant bound for small wrong-sign images"
desc: "The zero-completed negative source confines wrong-sign images to a triangle; binary divisibility then forces collinearity below an exact threshold."
tags: []
sources: []
id: L10511
statement: |
  Use p=243,q=128,R=115 and the pencil of L10506 for d>=1,s>=1.
  For a binary prefix of length L=d+s put
  xi=(R/p)sum_(j=0)^(L-1) e_j(q/p)^j and assume xi>0.
  Let P_1,P_2 in K_(d,s) satisfy N_i>0,S_i<0, and let
  E_i=max(sum positive coefficients, minus sum negative coefficients).
  Then |N_1S_2-N_2S_1| <= q^(2d)(q/p)^(2s) E_1 E_2/(R xi).
  In particular, E_1 E_2 < R xi p^(2s)/q^(d+s) implies
  N_1S_2-N_2S_1=0.
status: proved
tier: 0
depends_on: [L10506]
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T23:02:19Z
---

# A determinant bound for small wrong-sign images

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10511_ge_thin_wrong_sign_images/_proof|_proof]]: The zero-completed negative source confines wrong-sign images to a triangle; binary divisibility then forces collinearity below an exact threshold.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/short_forms|source-conditioned selection argument]]
explains the role and limits of this result in GE_bin, which remains open.

## Roadmap

There is no open deduction in the stated result. It does not supply an affordable nonvanishing form on every hypothetical positive source.

## How to verify

Read the statement and its proof. The
[[research/spine_potential/ge_bin_source_forms/evidence/_index|shared exact evidence]]
checks retained finite witnesses and algebra, not the infinite exclusion.
From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
