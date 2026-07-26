---
name: g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence
desc: |
  Machine evidence for L411: the TP gcd bound
  gcd(rho_c(u^m v^n), D) <= |D|/2 re-verified over the exhaustive
  small-slope Farey grid (p <= 13, q <= 8, m, n <= 3 quick; p <= 21,
  q <= 13, m, n <= 4 full), both signs, exact integers.
tags: []
sources: []
created: 2026-07-24T12:16:04Z
updated: 2026-07-24T12:16:04Z
---

# g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence

[[g0_cycles/L411_theorem_tp_christoffel_exclusion/_index|..]]

[[g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/main.py|main.py]]:
Exact-integer certificates of the TP gcd bound on the small-slope Farey grid:
gcd(rho_c(u^m v^n), D(u^m v^n)) <= |D(u^m v^n)|/2 at both signs c for every
regenerated same-sign Farey-adjacent Christoffel pair and every concatenation
exponent in range (quick grid seconds, `--full` under a minute).

***

`main.py` (deterministic, exact integers, exit 0 = green;
seconds quick, under a minute full) regenerates the lower
Christoffel words, selects every same-sign Farey-adjacent pair
with |D(u) D(v)| >= 2, and checks the gcd bound on every
concatenation u^m v^n in range (4176 cases quick, 20480 full).
