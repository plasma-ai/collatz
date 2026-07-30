---
name: g0_cycles/L575_corner_deviation_gap_fence/evidence
desc: |
  Machine evidence for L575, two independently written legs: the
  fence (letter/run laws brute-forced, the repaired cell translation
  swept under v_2(n+1) < A, the predecessor witness checked outside
  that fence, and the closed-form caps
  s_2 <= 114 / 190, the s_1 >= 49 band condition, the h <= 138 comb
  cap, and the vacuity verdicts on L573/L574 -- L573's r >= 145
  tail threshold verified against its exact guard inequality rather
  than asserted as a literal comparison; 15 checks), and a
  no-shared-code re-derivation of every cap in pure integer
  arithmetic including the witness that the superseded iterated
  bound is not an element upper bound (12 checks).
tags: []
sources: []
created: 2026-07-29T13:37:02Z
updated: 2026-07-29T13:37:02Z
---

# g0_cycles/L575_corner_deviation_gap_fence/evidence

[[g0_cycles/L575_corner_deviation_gap_fence/_index|..]]

[[g0_cycles/L575_corner_deviation_gap_fence/evidence/main.py|main.py]]:
entry point; exit 0 = green. Runtime ~5 s; runs util/gap_bound.py
then util/independent_caps.py.

***

Run `python3 main.py`; exit 0 = green (both legs must pass).
