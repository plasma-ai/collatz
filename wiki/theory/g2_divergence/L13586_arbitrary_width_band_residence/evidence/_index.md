---
name: theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence
desc: |
  Pure-Python exact integer and rational checks for L13586: m = ceil(log_(3/2) W)
  for ten widths, W = 8 match with L13569, run and envelope identities, boundary
  cases, and 14,430 tight-X random orbit stretches across
  W in {2, 3, 4, 5, 8, 12, 16, 32, 64, 100}.
tags: []
sources: []
created: 2026-12-07T09:24:43Z
updated: 2026-12-09T06:56:03Z
---

# theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence

[[theory/g2_divergence/L13586_arbitrary_width_band_residence/_index|..]]

[[theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/verify/_index|verify/]]: Independent verification records for L13586: refutation_review/ holds the
fresh-context refutation-charge whole-claim review of the claim as frozen on
2026-12-09T05:47:22Z (verdict refutation-failed; grade pass, tier 1 asserted
conditional on the 16 required evidence edits outside statement), the record
L13586's tier 1 cites.

***

## What is checked

[main.py](main.py) runs pure-Python exact integer and rational checks for
[[theory/g2_divergence/L13586_arbitrary_width_band_residence/_index|L13586]]:

1. **Width exponents and `L13569` match.** Computes
   $m=\lceil\log_{3/2}W\rceil$ via exact integer comparison
   $3^m\ge W\cdot 2^m$ for $W\in\{2,3,4,5,8,12,16,32,64,100\}$ and
   verifies $m=6$, $5(m+1)=35$, and $5m-6=24$ at $W=8$.
2. **Boundary and edge cases.** Verifies stretch-level clause (a) bounds
   in exact rational arithmetic for $m=1$ ($W=1+10^{-9}$ and $W=3/2$),
   $N=0$, $N=1$ (zero-visit and single-visit), and a tight $u<v$
   stretch ($9\to 7$ at $W=3/2$).
3. **Random stretches across 10 widths.** Computes $(d,G,\text{pd})$ on
   orbits from odd starts $z_0\in[1,999]$ and $2^k-1$
   ($k\in\{12,15,20,25,31\}$), cross-checks backward $G$ against the
   unconditional forward horizon $32^j>27^j(x+1)^3$, verifies Lemma 1
   ($T$ and $O$ forms) and Lemma 2(i)–(iii) across all steps, and checks
   both inequalities of clause (a) in exact rational arithmetic with
   tight $X=WL_J$ across 14,430 random stretches (fewer in `--quick`
   mode) with zero violations.

## How to run

From the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py
