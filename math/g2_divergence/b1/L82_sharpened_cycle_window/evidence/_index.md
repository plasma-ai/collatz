---
name: g2_divergence/b1/L82_sharpened_cycle_window/evidence
desc: |
  Machine evidence for L82: the crossing identity as a rational
  function identity on an exact grid, the 4 < 6 positivity
  certificate, certified rational brackets on both window edges
  (series with explicit tail bounds; Y < X < U with the proved gap
  and width orders), and sign-specificity controls on the known
  3n-1 cycles and the trivial cycle -- all exact arithmetic.
tags: []
sources: []
created: 2026-07-24T06:16:03Z
updated: 2026-07-24T06:16:03Z
---

# g2_divergence/b1/L82_sharpened_cycle_window/evidence

[[g2_divergence/b1/L82_sharpened_cycle_window/_index|..]]

[[g2_divergence/b1/L82_sharpened_cycle_window/evidence/main.py|main.py]]:
Exact verifier (exit 0 = green, < 1 s): the crossing identity as a
rational-function identity via vanishing on a rational grid, the 4 < 6
positivity certificate with eps > 0, certified atanh-series brackets on
both window edges giving Y < X < U with gap > 2^-74 and width > 2^-72,
and sign-specificity controls -- the 3n-1 cycles at 5 and 17 satisfy the
exact minus-sign identity with density above the edge, the trivial 3n+1
cycle sits below the window and under the V-floor. Fractions only, no
floats.

***

All legs live in `main.py` (--quick and full modes; both under a
second). Exact integer/rational arithmetic only; no floats.
