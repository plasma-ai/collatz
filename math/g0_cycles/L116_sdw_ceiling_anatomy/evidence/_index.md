---
name: g0_cycles/L116_sdw_ceiling_anatomy/evidence
desc: |
  Machine evidence for L116: certified two-sided enclosures of the
  constants of record (c*, c_2, the intermediate line, with the
  pre-correction transcription values falling outside), the 0.46057
  rounding-direction certificate and part-B floor-hypothesis
  arithmetic, the seeded run-condition chain,
  the cousin sign audit, the m = 100 flat-fixpoint and tower-ceiling
  enclosures, the corrected range-split bootstrap certificates, and
  the two-sided floor-window crossover. Exact arithmetic only.
tags: []
sources: []
created: 2026-07-23T17:12:37Z
updated: 2026-07-23T17:12:37Z
---

# g0_cycles/L116_sdw_ceiling_anatomy/evidence

[[g0_cycles/L116_sdw_ceiling_anatomy/_index|..]]

[[g0_cycles/L116_sdw_ceiling_anatomy/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green, < 5 s): 33 exact checks covering the constants of
record two-sidedly, the rounding certificate and part-B floor-hypothesis
arithmetic, the run-condition chain on seeded tuples, the cousins, the flat
fixpoint at m = 100, the range-split bootstrap, and the floor-window crossover
enclosure (2.3e8, 2.6e8).

***

`main.py` re-verifies every numerical claim of the page in exact
arithmetic (int/Fraction; certified atanh-series enclosures of
ln 2 / ln 3; rational delta bounds certified by integer power
comparisons; no floats): the constants of record two-sidedly with
the pre-correction transcription values falling outside their
enclosures, the 0.46057 rounding-direction certificate together
with the part-B floor-hypothesis arithmetic (the 9.2e-6 rounding
budget, absorption at x_min = 3.3e4 but not 3.0e4, the printed
fudge's x_min ~ 3.0e5 bracket, c*_free pinned below 12.72), the
orbit valuation formula and run-condition product chain on seeded
tuples,
the cousin sign audit (-1, -5, -17), the m = 100 flat fixpoint
against the tower ceiling, the corrected range-split bootstrap with
ratio-monotone propagation, and the floor-window crossover.
Runtime under 5 seconds; deterministic.
