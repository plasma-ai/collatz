---
name: wall/wallb/d1/L298_floor_word/evidence
desc: |
  Machine evidence for L298: WD0 collapse against orbit truth on
  a fresh battery (with a perturbed-recursion control), WD1
  uniqueness by two independent enumeration methods including the
  full 3,124,550- and 10,015,005-word brutes, the exact funded
  ladder boundary with its slope certificate, WD2 threading
  values, and the WD3 census with all counts. Exact integers
  everywhere. Quick ~1 s, full ~2 min, exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:06:41Z
updated: 2026-07-24T01:06:41Z
---

# wall/wallb/d1/L298_floor_word/evidence

[[wall/wallb/d1/L298_floor_word/_index|..]]

[[wall/wallb/d1/L298_floor_word/evidence/main.py|main.py]]: Exact-integer
verifier (exit 0 = green, ~1 s --quick, ~2 min full): the WD0 profile
collapse against orbit truth on a fresh four-seed battery with a
perturbed-recursion control that must break, WD1 tight-cell uniqueness
by two independent enumerators (full mode adds the exhaustive
3,124,550-word brute at (17, 27) and the 10,015,005-word brute at
(19, 30)), the funded tight ladder's exact boundary (dead at odd
O <= 15, alive at 17..23) with its slope certificate, WD2 threading
values at the four ladder cells, and the WD3 census to N = 45 with the
tight-cell uniqueness, branching, and slack counts.

***

Run `python main.py` (full) or `python main.py --quick`; exit 0
with 12 checks (full) / 8 checks (quick) is green. Quick ~1 s;
full ~2 min, dominated by the two exhaustive brutes (all
C(26, 17) = 3,124,550 interior words at (17, 27), all
C(29, 19) = 10,015,005 at (19, 30)) whose committed transcript in
`output/` is a courtesy snapshot of one run -- the brutes are
cheap enough to re-run and carry no evidentiary weight as bytes.
