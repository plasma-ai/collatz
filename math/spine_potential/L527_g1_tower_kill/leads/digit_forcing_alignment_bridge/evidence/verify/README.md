---
name: spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/evidence/verify/README
title: First independent verification cycle — adopted keeper legs
desc: |
  Verdict summary, rerun commands, and provenance for the six adopted
  keeper legs of the bridge package's first independent verification
  cycle (frozen pin 402c91c3; report on the steward's branch).
tags: []
sources: []
created: 2026-08-01T03:42:47Z
updated: 2026-08-01T03:42:47Z
---

# First independent verification cycle — adopted keeper legs

Source: the sealed fresh-context verify steward's six-lot first-cycle
report on this package, frozen pin `402c91c3` (the post-repair bytes).
Verdicts, in dependency order: lots 1 (THEOREM A), 2 (Corollary B +
the `M=1` witness), 4 (THEOREM N2), and 6 (package-head equivalence +
forcing-additional) `refutation-failed`; lots 3 (THEOREM N1 +
COROLLARY N1′) and 5 (THEOREM R2) `refuted-as-stated` — in both, the
core mathematics survived (N1(1)–(5); R2's endpoint family whole:
forcing, suffix inventory, strong H1, DIV*, aperiodicity, exact
super-criticality) and the defect is the two-scalar interchange
repaired on the page (`δ` vs `δ̂`) plus the whole-wedge overreach.
The full report rides the steward's branch
(`main.collatz.verify_df_bridge2`, REPORT.md).

The six keeper legs below are the steward's structurally disjoint
reproductions, adopted verbatim (only renamed `lotN_reproduce.py`).
Each is stdlib-only and exit-determining with a named failing input.
Run from the repository root with `python3`:

```sh
python3 lot1_reproduce.py --qmax 10 --rmax 12
python3 lot2_reproduce.py --kmax 512 --cycle-windows 64
python3 lot3_reproduce.py --tmax 20 --lmax 18 --prefix-family-max 512
python3 lot4_reproduce.py
python3 lot5_reproduce.py
python3 lot6_reproduce.py
```

(Paths relative to this directory. Lots 3 and 5 were re-run fresh at
the grading seat from branch bytes and reproduced their recorded
outputs exactly — `TOTAL_BAD=0` with the recorded failing inputs
`--overstrengthen` / `--erase-carry-gap` firing.)
