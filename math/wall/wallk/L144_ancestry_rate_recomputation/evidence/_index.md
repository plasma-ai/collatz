---
name: wall/wallk/L144_ancestry_rate_recomputation/evidence
desc: |
  Machine evidence for L144: tables re-derived per sign from the
  congruence definition, exact floor/ceiling Perron certificates
  nested in the statement pins at k = 2..5 both signs, gamma power
  checks, ladder integers, and the exactly certified 729-selection
  landscape at level 3. Quick ~0.2 s; full ~2.5 s.
tags: []
sources: []
created: 2026-07-23T21:55:47Z
updated: 2026-07-23T21:55:47Z
---

# wall/wallk/L144_ancestry_rate_recomputation/evidence

[[wall/wallk/L144_ancestry_rate_recomputation/_index|..]]

[[wall/wallk/L144_ancestry_rate_recomputation/evidence/main.py|main.py]]:
Exact-certificate verifier (int/Fraction in every check, floats only
propose candidates; exit 0 = green, ~2.5 s full / ~0.2 s --quick):
the level tables re-derived per sign from the congruence definition
with the negation gauge checked on finished tables, floor and ceiling
Perron certificates nested inside the statement's pinned brackets at
k = 2..5 both signs, the gamma_3 and gamma_5 power checks by pure
bigint, the strict ladder rise with rho_hi(5)^16 < 2^7, and the
level-3 landscape -- an exact ceiling certificate for every one of
the 729 selections, pinning the friendliest exponent in
(0.4612, 0.4614) and the calibration comparison.

***

The machine evidence of L144; entry point main.py (exact
arithmetic; quick ~0.2 s, full ~2.5 s).
