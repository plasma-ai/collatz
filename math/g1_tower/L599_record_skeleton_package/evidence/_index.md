---
name: g1_tower/L599_record_skeleton_package/evidence
desc: |
  Independent exact-integer harness for the record-skeleton package:
  parts (a)-(g) checked at every time/anchor/hop of every swept orbit
  — every Q_i = 0 anchor included — with the exact-rational carry-tax
  telescope and four mutation controls (drop-3^t, first-deep-anchor,
  iff-at-Q=0, drop-deferral-term), all required to fire.
tags: []
sources: []
created: 2026-07-30T05:50:00Z
updated: 2026-07-30T16:13:53Z
---

# g1_tower/L599_record_skeleton_package/evidence

[[g1_tower/L599_record_skeleton_package/_index|..]]

[[g1_tower/L599_record_skeleton_package/evidence/main.py|main.py]]:
the whole harness — the orbit sweep, parts (a)-(g), the exact-rational
telescope, and the four mutation controls; prints a JSON verdict and
exits 0 iff zero failures with all four controls firing.

[[g1_tower/L599_record_skeleton_package/evidence/verify/_index|verify/]]: The keeper harness of the independent adversarial pass that
adjudicated the pre-repair statement refuted-as-stated -- the
unqualified twin-symmetry clause fell to the exact 5 -> 7 -> 10 -> 5
certificate this leg carries -- while the plus-lane package (a)-(h)
survived: direct all-pairs comparisons at every relevant
time/anchor, no suffix-array primitive shared with the author. The
repaired statement's PLUS-LANE ONLY fence consumed those findings.

***

`main.py` is an independent implementation (no code shared with any
census or attack driver); all verdicts are exact-integer, with the
carry-tax telescope in exact rationals, and each orbit is run to 1
plus a 64-step buffer so every future max is attained inside the
window. Two modes, both ending `"result": "PASS"` with zero failures
and all four controls firing:

- Bare `python3 main.py` sweeps odd seeds `3..2000` plus the fixed
  extras 26623, 908577341, `2^20 − 1` and `2^31 − 1` — 1,003 orbits,
  under a second: 81,823 (a)-checks, 15,477 (b)-scans (15,477
  identities, 14,377 disjointness checks), 15,380 (c)-caps, 12,468
  THEOREM-U hops plus 1,003 telescopes, 16,310 (e)-attainers, 11,222
  (f)-iffs, 10,122 (g)-identities; controls M1 72,732 / M2 9,913 /
  M3 3,881 / M4 691.
- `python3 main.py 20000` is the full documented run — odd seeds
  `3..20000` plus the four extras, 10,003 orbits, a few seconds:
  969,298 (a)-checks, 193,182 (b)-scans (193,182 identities, 177,299
  disjointness checks), 187,302 (c)-caps, 163,173 THEOREM-U hops plus
  10,003 telescopes, 202,311 (e)-attainers, 139,641 (f)-iffs, 123,758
  (g)-identities; controls M1 845,717 / M2 115,011 / M3 47,554 /
  M4 9,829.
