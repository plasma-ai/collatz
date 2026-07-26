---
name: models_computation/L498_m3_survival_upper_bound/evidence
desc: |
  Machine evidence for L498: both integer inequalities in full,
  the swept Beatty floor, the exact tilt identity at t = 41/24,
  the isolating interval by cross-multiplication, the per-k chain
  against a locally rebuilt survivor count, and three
  mutation-falsifiability legs. Exact integer and Fraction
  arithmetic; quick ~0.07 s, full ~0.08 s.
tags: []
sources: []
created: 2026-07-23T16:31:07Z
updated: 2026-07-23T16:31:07Z
---

# models_computation/L498_m3_survival_upper_bound/evidence

[[models_computation/L498_m3_survival_upper_bound/_index|..]]

[[models_computation/L498_m3_survival_upper_bound/evidence/main.py|main.py]]: Six-leg
exact verifier (integers and Fractions, ~0.08 s): the integer inequalities
3^41 < 2^65 and 65^65 < 2^65 24^24 41^41, the Beatty floor
65 nu3(k) >= 41k + 1 swept to k = 3000, the exact tilt identity at t = 41/24,
the isolating interval for R by cross-multiplication, the per-k chain
N3(k) <= tail(k) and N3(k)^65 <= R^k against a survivor count rebuilt from
the L47 excess-vector recursion, and three mutation probes (42-floor failure,
strict relaxation, un-shiftable interval).

***

***

One entry point, `main.py`, six legs A-F: the two integer
inequalities, the swept Beatty floor, the exact tilt identity, the
isolating interval, the per-k chain against a locally rebuilt
survivor count, and mutation-falsifiability controls.
