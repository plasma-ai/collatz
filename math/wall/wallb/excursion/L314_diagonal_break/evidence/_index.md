---
name: wall/wallb/excursion/L314_diagonal_break/evidence
desc: |
  Machine evidence for L314: the (24, 50) censuses both signs
  (1,185,295 / 1,025,548 excursions), the l = 21 clearance and the
  l = 22..24 floor failure with exact margin fractions, the unique
  letter-1 ray mechanism and its mod-3 death, the fixed-point sign
  read, the direct-BFS second route both signs, the minus floor row
  (equality only at l = 24), the {5,7} exclusion, and a planted
  violator through the same predicate object. Full ~4 s, --quick
  ~1 s; both exit 0.
tags: []
sources: []
created: 2026-07-24T01:08:42Z
updated: 2026-07-24T01:08:42Z
---

# wall/wallb/excursion/L314_diagonal_break/evidence

[[wall/wallb/excursion/L314_diagonal_break/_index|..]]

[[wall/wallb/excursion/L314_diagonal_break/evidence/main.py|main.py]]:
Exact-integer census verifier (exit 0 = green, ~4 s full / ~1 s
--quick): the (24, 50) break census (1,185,295 excursions) with the
continuity gate to the certified l <= 20 frontier, the l = 21
clearance certifying X_+(21) = 42 = 2l, the break X_+(22..24) =
43/44/45 below the 2l floor with exact margin fractions, the unique
letter-1 ray mechanism 377 -> 251 -> 167 -> 111 and its mod-3 death,
the fixed-point sign read, an independent backward-BFS route agreeing
cell-by-cell at both signs, the minus-side floor row (equality only
at l = 24), the {5, 7} exclusion, and a planted-violator control
through the same predicate object.

***

The suite is a fresh implementation on the shared harness; its
regression gate against the certified l <= 20 cells is continuity
with L306, not independent evidence for the primitives. Every
load-bearing numeric of the statement is asserted: census totals and
per-length counts, window sizes, X_+(21..24) = 42/43/44/45 against
2l, the exact margin fractions at l = 21..24, the unique tight and
min-deep witnesses with their walk words, the ray
377 -> 251 -> 167 -> 111 and the no-predecessor death at 111, the
direct-route rows at both signs (budget 48), the full minus floor
row with its single equality cell at l = 24, and the {5,7} 2-cycle
theorem with its 0/12 census corroboration. Controls: the planted
in-window violator (l = 21, E = 44, deep = 3) must be flagged by THE
SAME below-floor predicate function object that reads the live
windows -- a reader that ignores the census or the threshold fails
it. Runtimes measured on the committed bytes: full ~4 s, --quick
~1 s (quick keeps the last certified cell, the first break cell, the
first mechanism step, the control, and the minus floor to l = 22).
