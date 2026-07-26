---
name: g0_cycles/L227_w92_cor5_population/evidence
desc: |
  Machine evidence for L227: the certified continued-fraction chain
  of delta = log2(3) (term extraction, unimodularity, sign
  alternation), the corner-cell pinning enclosures, the scan frame
  (K_ceil(92), theta_cor5), the Cramer box bounds, the exhaustive
  nine-row box scan with certified interval predicates, and the twin
  pinning gate (the mirrored machinery admits all three realized
  3n-1 cycles).
tags: []
sources: []
created: 2026-07-23T16:55:09Z
updated: 2026-07-23T17:03:31Z
---

# g0_cycles/L227_w92_cor5_population/evidence

[[g0_cycles/L227_w92_cor5_population/_index|..]]

[[g0_cycles/L227_w92_cor5_population/evidence/main.py|main.py]]: entry point;
exit 0 = green. Runtime ~0.5 s (--bits 700 rerun ~1 s).

***

Run `python3 main.py` (BITS = 500), then `python3 main.py --bits 700`
for the stability rerun; exit 0 = green. Exact rational interval
arithmetic throughout; order predicates raise on straddle.
