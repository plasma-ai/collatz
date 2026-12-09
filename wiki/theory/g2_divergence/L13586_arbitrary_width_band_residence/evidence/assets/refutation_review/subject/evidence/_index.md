---
name: theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence
desc: |
  Pure-Python exact checks for L13586: m = ceil(log_(3/2) W) for ten widths,
  W = 8 match with L13569, run and envelope identities, boundary cases, and
  14,430 random orbit stretches across W in {2, 3, 4, 5, 8, 12, 16, 32, 64, 100}.
tags: []
sources: []
created: 2026-12-07T09:24:43Z
updated: 2026-12-07T09:24:43Z
---

# theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence

[[theory/g2_divergence/L13586_arbitrary_width_band_residence/_index|..]]

[[theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py|main.py]]: ...

***

## What is checked

[main.py](main.py) runs pure-Python exact integer checks for
[[theory/g2_divergence/L13586_arbitrary_width_band_residence/_index|L13586]]:

1. **Width exponents and `L13569` match.** Computes
   $m=\lceil\log_{3/2}W\rceil$ via exact integer comparison
   $3^m\ge W\cdot 2^m$ for $W\in\{2,3,4,5,8,12,16,32,64,100\}$ and
   verifies $m=6$, $5(m+1)=35$, and $5m-6=24$ at $W=8$.
2. **Boundary and edge cases.** Verifies `N = 0`, stretches with zero
   or one visit to $U$, and $m=1$ ($W=3/2$, where $m-1=0$ starts can
   exit past $v$).
3. **Random stretches across 10 widths.** Computes exact $(d,G,\text{pd})$
   on orbits from odd starts $z_0\in[1,999]$ and $2^k-1$
   ($k\in\{12,15,20,25,31\}$), verifies Lemmas 1–2 on every transition,
   and checks clause (a) across 14,430 random stretches (fewer in
   `--quick` mode) with zero violations.

## How to run

From the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py
