---
name: g0_cycles/L5_real_relaxation_barrier/evidence
desc: |
  Machine evidence for L5: certified upper-convergent enumeration,
  exact witness inequalities at small floors, the certified
  witness condition at the 2^71 floor, and floor/sign controls.
  Run: python main.py [--quick].
tags: []
sources: []
created: 2026-07-23T17:03:15Z
updated: 2026-07-23T17:03:15Z
---

# g0_cycles/L5_real_relaxation_barrier/evidence

[[g0_cycles/L5_real_relaxation_barrier/_index|..]]

[[g0_cycles/L5_real_relaxation_barrier/evidence/main.py|main.py]]: Deterministic
exact verifier (integers, Fractions, certified rational enclosures; ~1 s):
enumerates convergents of log_2 3 from the certified enclosure and classifies
their sides (alternation, >= 12 uppers among the first 30, exact 2^n vs 3^k
agreement for n <= 600), checks the exact witness inequalities at floors B = 1
and B = 10, certifies the witness convergent at the 2^71 floor (k >= 6B,
delta_2 in (0, 1)), and pins the floor, sign, and integrality controls.

***

Run `python main.py` (or `python main.py --quick`); exit 0 = green.
