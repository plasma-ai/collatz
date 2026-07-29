---
name: wall/wallb/excursion/L306_window_extension/evidence
desc: |
  Machine evidence for L306: the (20, 42) census (118,629
  excursions), branch (i) at l = 13, 14 and branch (ii) at
  l = 15..20 with exact-integer floor clearance, planted-violator
  and inflated-bound controls through the same predicate object,
  exact margin fractions (min 61599857751/34359738368 at l = 18),
  and the direct-BFS second route both signs (2r at +1, r at -1).
  Runtimes: full ~2 s, --quick ~0.5 s; both exit 0.
tags: []
sources: []
created: 2026-07-24T00:44:25Z
updated: 2026-07-24T00:44:25Z
---

# wall/wallb/excursion/L306_window_extension/evidence

[[wall/wallb/excursion/L306_window_extension/_index|..]]

[[wall/wallb/excursion/L306_window_extension/evidence/main.py|main.py]]:
Exact-integer verification of the extension census (118,629 excursions at L <=
20, E <= 42): the L297 continuity gate at (12, 26), the monotone budgets
B_cert(13..20), emptiness of windows l = 13, 14, the branch-(ii) clearance deep *
2 * 3^l >= 4^l at every member of the six live windows with exact margin
fractions, two executed controls (a planted in-window violator and the
inflated-bound re-cut), and an independent backward-BFS second route. Full ~2
s; `--quick` trims the census.

***

The suite is a fresh implementation on the shared harness. Its
regression gate against the l <= 12 certification is continuity with
L297, not independence (the statement's numbers were reproduced by
three disjoint routes before the claim was relied on -- see Standing on
the claim page). Both controls run through the same predicate object
that clears the live windows: a planted in-window violator and an
inflated-bound re-cut of the empty l = 13 window. Runtimes measured
on the committed bytes: full ~2 s, --quick ~0.5 s.
