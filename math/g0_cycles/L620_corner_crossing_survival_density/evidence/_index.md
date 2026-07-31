---
name: g0_cycles/L620_corner_crossing_survival_density/evidence
desc: |
  L620's engines (stdlib, exact integers/Fraction): main.py -- part (A)
  exhaustively on 19,530 crossing profiles, part (B)'s identity and kill
  threshold at 37 real (cell, band, x) instances against brute-force cell
  arithmetic, sigma_1/sigma_2 as exact rationals with one-sided bracketed
  tails checked against the door's recorded constants and the dmax(g)
  divergence at g = 11, the band population law against L369's certified
  r = 20 count (6.4e-13 relative) and the growth constant against the
  certified census ladder; expected terminal line ALL CHECKS PASSED.
  sigma3_exact.py -- an independent implementation (no shared code):
  sigma_1/sigma_2 recomputed by its own accumulation (printed rationals
  must agree with main.py's), sigma_3 bracketed to 2.2e-15 by the direct
  six-fold sum with exact dyadic accumulators and one-sided truncation,
  Lemma E's depth-3 DP bound validated (deficit 5.141e-6 > 0), the
  depth-3 pricing rows, two planted controls, and a --mutate mode that
  must exit 1; expected terminal line RESULT: ALL CHECKS PASSED (~2 min).
tags: []
sources: []
created: 2026-07-31T23:24:34Z
updated: 2026-07-31T23:24:34Z
---

# g0_cycles/L620_corner_crossing_survival_density/evidence

[[g0_cycles/L620_corner_crossing_survival_density/_index|..]]

[[g0_cycles/L620_corner_crossing_survival_density/evidence/main.py|main.py]]: ...

[[g0_cycles/L620_corner_crossing_survival_density/evidence/sigma3_exact.py|sigma3_exact.py]]: ...

***

Both engines run standalone from the repo root on a stock Python 3
(standard library only) and must exit 0 with their expected terminal
lines. The two engines share no code; their printed `sigma_1 = p/q` and
`sigma_2 = p/q` rationals must agree exactly — that agreement is the
in-tree cross-implementation check.
