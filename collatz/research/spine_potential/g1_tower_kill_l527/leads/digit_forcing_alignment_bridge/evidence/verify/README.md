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

Source: the sealed fresh-context verifier's six-claim batch report on
this package, frozen pin `402c91c3` (the post-repair bytes,
byte-identical to the card here).
Verdicts, in dependency order: subjects 1 (THEOREM A), 2 (Corollary B +
the `M=1` witness), 4 (THEOREM N2), and 6 (package-head equivalence +
forcing-additional) `refutation-failed`; subjects 3 (THEOREM N1 +
COROLLARY N1′) and 5 (THEOREM R2) `refuted-as-stated` — in both, the
core mathematics survived (N1(1)–(5); R2's endpoint family whole:
forcing, suffix inventory, strong H1, DIV*, aperiodicity, exact
super-criticality) and the defect is the two-scalar interchange
repaired on the page (`δ` vs `δ̂`) plus the whole-wedge overreach.
This page and the adopted legs are the six-claim batch report's corpus
record (the frozen pin `402c91c3` is the durable reference).

Grading: the verify vehicle asserts no tier; the record is graded
ASSERTED by a non-author grader, with the decisive exhibits re-verified
by hand by that grader (the opposite-sign family `O_t = 7`,
`C_t = 2059·2^{t−8}`, `δ(t,2) = 1` vs `δ̂(t,2) = 9 − t`) and the
subject-3/subject-5 keeper legs re-run from branch bytes. Dependency audit:
L577 (live tier 1) is the sole external load-bearing premise; L260
(tier 2) supplies only the map/parity convention; L601 is consumed as
definitional notation only, never its TIF* equivalence; L527 is the
target, never a premise. An earlier attempted cycle was voided by an
isolation breach and carries zero verification weight — this record
is the package's first completed cycle.

The six keeper legs below are the verifier's structurally disjoint
reproductions, adopted verbatim (only renamed; see File names below).
Each is stdlib-only and exit-determining with a named failing input:

- `theorem_a_reproduce.py` — THEOREM A, endpoint-first backward
  reconstruction over all 4,004 all-one subwindows of `0^q 1^r 0`,
  `q ≤ 10`, `r ≤ 12` (fails on `--delete-plus-one`);
- `corollary_b_reproduce.py` — COROLLARY B + the `M = 1` amortization
  witness, direct integer dynamics on `M = 2^k` through `k = 512`,
  32,832 late windows (fails on `--perturb-representative`);
- `theorem_n1_reproduce.py` — THEOREM N1, strict-past branch-tree with
  33,493,498 eligible windows including the opposite-sign family
  (fails on `--overstrengthen`);
- `theorem_n2_reproduce.py` — THEOREM N2, direct-lift run-coordinate audit,
  135 run triples, exact toll index `2^{g+d'}` (fails on
  `--delete-two-power`);
- `theorem_r2_reproduce.py` — THEOREM R2, quadratic all-future pd score
  audit + analytic pd intervals + the `δ`/`δ̂` scalar family (fails on
  `--erase-carry-gap`);
- `package_head_reproduce.py` — package head, inverse-endpoint-branch audit
  on 98,304 rows, 24/24 coarse `(t, D, O_t)` groups mixed zero/nonzero
  packets (fails on `--force-nonzero`).

Run from the repository root with `python3`:

```sh
python3 theorem_a_reproduce.py --qmax 10 --rmax 12
python3 corollary_b_reproduce.py --kmax 512 --cycle-windows 64
python3 theorem_n1_reproduce.py --tmax 20 --lmax 18 --prefix-family-max 512
python3 theorem_n2_reproduce.py
python3 theorem_r2_reproduce.py
python3 package_head_reproduce.py
```

(Paths relative to this directory. Subjects 3 and 5 were re-run fresh by
the grader from branch bytes and reproduced their recorded
outputs exactly — `TOTAL_BAD=0` with the recorded failing inputs
`--overstrengthen` / `--erase-carry-gap` firing.)

File names. The verifier's legs retained under `evidence/verify/` keep the
checks they had when frozen and are filed under names that say what they check:
`lot1_reproduce.py` as `theorem_a_reproduce.py`, `lot2_reproduce.py` as
`corollary_b_reproduce.py`, `lot3_reproduce.py` as `theorem_n1_reproduce.py`,
`lot4_reproduce.py` as `theorem_n2_reproduce.py`, `lot5_reproduce.py` as
`theorem_r2_reproduce.py`, `lot6_reproduce.py` as `package_head_reproduce.py`.
This is path maintenance only, recorded in Git; no check, datum or verdict was
edited.

Vocabulary. The batch-verification words of the original ('lot', 'pooled') are
written 'subject' and 'batch' in the retained text, under convention 9; subject
revision, paths, scope, dates, findings and verdicts are unchanged.
