---
name: wall/wallb/value_law/L254_letter_residue_shift_invariance/evidence
desc: |
  Machine evidence for L254: the D_r order table and the exact
  valuations, the P1 up/down shift battery with the Delta formula
  at anchors 1, 5, 7, 11, 25 both signs, the tightness trichotomy
  (+1 shifts and wrong-period D_{r-1} shifts all break), fresh-q
  and composite-q legs, the strip/tail onsets with constant tails,
  the past-strip D_{r+1} agreement, the width law, the c = +1
  collapse table with unique beaters, cell periodicity, and both
  companion exhibits. Quick ~0.1 s, full ~0.2 s.
tags: []
sources: []
created: 2026-07-23T23:53:39Z
updated: 2026-07-23T23:53:39Z
---

# wall/wallb/value_law/L254_letter_residue_shift_invariance/evidence

[[wall/wallb/value_law/L254_letter_residue_shift_invariance/_index|..]]

[[wall/wallb/value_law/L254_letter_residue_shift_invariance/evidence/main.py|main.py]]:
Exact-integer verifier: the order table D_r = ord_{q^r}(2) with exact
valuations, the Theorem P1 up/down shift battery at q = 3 (both signs, r <= 4)
and the fresh-q legs at q in {5, 7, 9, 11, 15}, the tightness trichotomy
negatives (zero exceptions), the strip/tail onsets with the comparison modulus
and the strip-width law tables, the c = +1 collapse table with unique beating
anchor preimages, cell-set periodicity, and the companion exhibits. ~0.1 s
quick, ~0.2 s full.

***

Run `python3 main.py` (add `--quick` for the reduced battery
fence E <= 12, anchors 1 and 5, r <= 3; the pinned fence-wide
strip/tail, agreement, width, collapse, and periodicity checks
are full-mode only). Exit 0 = green; exact integer arithmetic
only. Quick ~0.1 s, full ~0.2 s.
