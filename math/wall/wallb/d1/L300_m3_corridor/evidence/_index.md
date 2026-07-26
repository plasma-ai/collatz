---
name: wall/wallb/d1/L300_m3_corridor/evidence
desc: |
  Machine evidence for L300: the exhaustive kill table N <= 13,
  the (9, 14) floor with its exact margin and triple tightness,
  the near-floor ladder with exact dead margins at N = 15 and 16,
  the open-above witness table (N <= 40 quick, N <= 60 full), the
  O-floor, the FR3 face compares, a fresh battery fence scan, and
  falsifier controls. Exact integers in every verdict path. Quick
  and full both ~0.1 s, exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:52:45Z
updated: 2026-07-24T01:52:45Z
---

# wall/wallb/d1/L300_m3_corridor/evidence

[[wall/wallb/d1/L300_m3_corridor/_index|..]]

[[wall/wallb/d1/L300_m3_corridor/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green, well under 1 s in both modes; eight checks): the
exhaustive N <= 13 kill table, the (9, 14) floor cell with its exact margin and
triple tightness, the near-floor ladder with exact dead margins at N = 15 and
16, the open-above boundary and witness family O = ceil(9N/14) by actual
integer inequalities, the O-floor at O = 1..8, the FR3 (3, 4) face, the battery
fence scan, and named falsifier controls.

***

One suite, `main.py`, on the shared harness (`--quick` and full both
well under a second; full extends the open-above witness table from
N <= 40 to N <= 60; exit 0 = green). Eight checks: the kill table,
the floor cell with its pinned margin 1567162698576281600 and triple
tightness, the ladder with the exact dead margins 3796662914534375424
(N = 15) and 20224849900967362560 (N = 16), the openness boundary
and witness family O = ceil(9N/14) by actual integer inequalities,
the O-floor at O = 1..8, the FR3 (3, 4) face, the battery fence (17
segments at the 41 fence, 2 funded, min funded max-run 5 -- no
funded M_seg <= 3), and named falsifier controls fed through the
same predicates.
