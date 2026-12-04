---
name: theory/g0_cycles/L350_two_charge_census/evidence
desc: |
  Machine evidence for L350, exact integers throughout: the split
  determinant arithmetic at the corner cell, all seven statistic
  values of record over the full 125970-word ensemble, the bijection
  at three charges (100343 pairs — chains regenerate their words,
  fully injective, per-d' spot values), exhaustive window-scan vs
  bijection set equality at the toy cells over a 44-pair charge
  menu, the balanced-cut rider shown load-bearing, and the sign
  structure.
tags: []
sources: []
created: 2026-07-24T12:45:03Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L350_two_charge_census/evidence

[[theory/g0_cycles/L350_two_charge_census/_index|..]]

[[theory/g0_cycles/L350_two_charge_census/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/theory/g0_cycles/L350_two_charge_census/evidence/main.py --quick` for the fast pass (14 checks, ~5 s:
one big-cell bijection leg, a 12-pair toy menu) or
`uv run --no-sync python wiki/theory/g0_cycles/L350_two_charge_census/evidence/main.py`
for the full run (27 checks, ~30 s: all three bijection legs, the
full 44-pair toy menu, the anchor and load-bearing-rider checks).
Exact integer arithmetic throughout — no floating point anywhere.
