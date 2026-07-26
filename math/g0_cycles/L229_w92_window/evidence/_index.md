---
name: g0_cycles/L229_w92_window/evidence
desc: |
  Machine evidence for L229: the window lower end certified both ways
  (the strict-bound rounding direction), the exact ceil-enclosure of
  the kill threshold X*, the m2 = 91 premise at floor X* itself, the
  premise ceiling xbar_max(91) with the 12.15 percent margin, and the
  second-window closure chain (X*(90) < xbar_max(91), the Cor-5 cap
  below xbar_max(90), the m2 = 90 premise above the cap).
tags: []
sources: []
created: 2026-07-23T16:59:20Z
updated: 2026-07-23T16:59:20Z
---

# g0_cycles/L229_w92_window/evidence

[[g0_cycles/L229_w92_window/_index|..]]

[[g0_cycles/L229_w92_window/evidence/main.py|main.py]]: entry point; exit
0 = green. Runtime ~0.5 s (--bits 700 rerun ~1 s).

***

Run `python3 main.py` (BITS = 500), then `python3 main.py --bits 700`
for the stability rerun; exit 0 = green. Exact rational interval
arithmetic throughout; order predicates raise on straddle.
