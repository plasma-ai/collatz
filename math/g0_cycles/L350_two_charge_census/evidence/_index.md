---
name: g0_cycles/L350_two_charge_census/evidence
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
updated: 2026-07-24T12:45:03Z
---

# g0_cycles/L350_two_charge_census/evidence

[[g0_cycles/L350_two_charge_census/_index|..]]

[[g0_cycles/L350_two_charge_census/evidence/main.py|main.py]]: The evidence
program: setup arithmetic (p prime, q = 5^2 * 149 * 991, Delta2 = p q), the
residue-histogram pair statistic at (13,21), the pair-to-chain bijection with
full chain verification and injectivity at charges (1,1), (3,-1), (13,3), the
independent window-scan census with certified window bounds at toy cells (5,8)
and (5,9), set-equality and load-bearing-rider checks, and sign structure. ~15 s
--quick, ~30 s full.

***

Run `python3 main.py --quick` for the fast pass (14 checks, ~15 s:
one big-cell bijection leg, a 12-pair toy menu) or `python3 main.py`
for the full run (27 checks, ~30 s: all three bijection legs, the
full 44-pair toy menu, the anchor and load-bearing-rider checks).
Exact integer arithmetic throughout — no floating point anywhere.
