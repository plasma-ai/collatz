---
name: wall/wallb/excursion/L324_post_break_floor_law/evidence
desc: |
  Machine evidence for L324: both (28, 59) censuses (15,787,892 /
  13,657,201 excursions), the broken floor cells with exact margins,
  the state-deduped DP walk floors both signs, the split's exact
  equality quantifier and coasting arithmetic, the decomposition
  identity, the stem/toll/death mechanism, the minus row with its
  first break at l = 26, and planted controls at l = 25 AND l = 27
  plus a bound re-cut. Full ~36 s, --quick ~5 s; both exit 0.
tags: []
sources: []
created: 2026-07-24T01:17:48Z
updated: 2026-07-24T01:17:48Z
---

# wall/wallb/excursion/L324_post_break_floor_law/evidence

[[wall/wallb/excursion/L324_post_break_floor_law/_index|..]]

[[wall/wallb/excursion/L324_post_break_floor_law/evidence/main.py|main.py]]: Thirteen-leg
census-and-DP harness (exact integers; full ~36 s, `--quick` ~5 s): the
(24, 50) continuity gate, the post-break (28, 59) censuses at both signs
(15,787,892 / 13,657,201 excursions) with X_+(25..28) < 2l at every cell and
exact below-floor margins, the walk floors by state-deduped level DP, the
split's exact equality quantifier with anchor-coasting arithmetic, the
decomposition identity from the independently computed B and X tables, the
unique tight witnesses with the 19-letter stem and toll re-entry mechanism,
the minus row with its first break at l = 26, planted in-window violator
controls at l = 25 and l = 27 with a bound re-cut, and the ceilings-only
forecast data leg.

***

The suite is a fresh implementation on the shared harness; its
regression gate against the l <= 24 cells is continuity with L314,
not independence. Route 2 (the state-deduped level DP) is a
different algorithm family from the census's path enumeration, and
the decomposition identity is checked from the two independently
computed tables. The planted-violator control runs at l = 25 AND at
l = 27 -- the 26..28-range control cell that the frozen estate had
left owed is authored here -- both through THE SAME below-floor
predicate function object that reads the live windows. Two house
rules from this row's verification history are followed by the suite
itself: numerics in check names are transcribed verbatim from the
computed objects (display slips historically came from paraphrase,
never from the recorded facts), and byte-stability attestations
should capture stdout only (a harness may write timing to stderr by
design). Runtimes measured on the committed bytes: full ~36 s,
--quick ~5 s (quick keeps the first post-break cell, the split cell
r = 25, the l = 25 controls, and the minus row through l = 25).
