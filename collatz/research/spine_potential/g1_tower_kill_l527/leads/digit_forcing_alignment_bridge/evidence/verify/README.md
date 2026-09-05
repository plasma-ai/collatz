---
name: research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/README
title: First completed independent verification cycle — adopted keeper legs
desc: |
  Verdict summary, grading and dependency-audit record, rerun
  commands, and provenance for the six adopted keeper legs of the
  bridge package's first completed independent verification cycle
  (frozen pin 402c91c3, the durable reference).
tags: []
sources: []
created: 2026-08-01T03:42:47Z
updated: 2026-09-05T00:54:50Z
---

# First completed independent verification cycle — adopted keeper legs

Source: the sealed fresh-context verify steward's six-lot report on
this package, frozen pin `402c91c3` (the post-repair bytes,
byte-identical to the card here).
Verdicts, in dependency order: lots 1 (THEOREM A), 2 (Corollary B +
the `M=1` witness), 4 (THEOREM N2), and 6 (package-head equivalence +
forcing-additional) `refutation-failed`; lots 3 (THEOREM N1 +
COROLLARY N1′) and 5 (THEOREM R2) `refuted-as-stated` — in both, the
core mathematics survived (N1(1)–(5); R2's endpoint family whole:
forcing, suffix inventory, strong H1, DIV*, aperiodicity, exact
super-criticality) and the defect is the two-scalar interchange
repaired on the page (`δ` vs `δ̂`) plus the whole-wedge overreach.
This page and the adopted legs are the six-lot report's corpus
record (the frozen pin `402c91c3` is the durable reference).

Grading: the verify vehicle asserts no tier; the record is graded
ASSERTED at a non-author seat, with the decisive exhibits re-verified
by hand at that seat (the opposite-sign family `O_t = 7`,
`C_t = 2059·2^{t−8}`, `δ(t,2) = 1` vs `δ̂(t,2) = 9 − t`) and the
lot-3/lot-5 keeper legs re-run from branch bytes. Dependency audit:
L577 (live tier 1) is the sole external load-bearing premise; L260
(tier 2) supplies only the map/parity convention; L601 is consumed as
definitional notation only, never its TIF* equivalence; L527 is the
target, never a premise. An earlier attempted cycle was voided by an
isolation breach and carries zero verification weight — this record
is the package's first completed cycle.

The six keeper legs below are the steward's structurally disjoint
reproductions, adopted verbatim (only renamed `lotN_reproduce.py`).
Each is stdlib-only and exit-determining with a named failing input:

- `lot1_reproduce.py` — THEOREM A, endpoint-first backward
  reconstruction over all 4,004 all-one subwindows of `0^q 1^r 0`,
  `q ≤ 10`, `r ≤ 12` (fails on `--delete-plus-one`);
- `lot2_reproduce.py` — COROLLARY B + the `M = 1` amortization
  witness, direct integer dynamics on `M = 2^k` through `k = 512`,
  32,832 late windows (fails on `--perturb-representative`);
- `lot3_reproduce.py` — THEOREM N1, strict-past branch-tree with
  33,493,498 eligible windows including the opposite-sign family
  (fails on `--overstrengthen`);
- `lot4_reproduce.py` — THEOREM N2, direct-lift run-coordinate audit,
  135 run triples, exact toll index `2^{g+d'}` (fails on
  `--delete-two-power`);
- `lot5_reproduce.py` — THEOREM R2, quadratic all-future pd score
  audit + analytic pd intervals + the `δ`/`δ̂` scalar family (fails on
  `--erase-carry-gap`);
- `lot6_reproduce.py` — package head, inverse-endpoint-branch audit
  on 98,304 rows, 24/24 coarse `(t, D, O_t)` groups mixed zero/nonzero
  packets (fails on `--force-nonzero`).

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
