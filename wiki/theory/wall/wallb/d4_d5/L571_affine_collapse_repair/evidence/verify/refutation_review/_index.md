---
name: theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L571 as frozen on 2026-10-07:
  the reviewer's report (the charge succeeds: (ii) and (iv) refuted as
  stated on one sentence each, witnesses x = 254 and s = 1; (v) proof
  defective, statement unresolved) with its legs, and the separate
  grader's grade (PASS; no tier asserted) with its checks; both
  fresh-context Claude Opus 5.5, named by role and model.
tags: []
sources: []
created: 2026-10-07T22:03:13Z
updated: 2026-10-07T22:08:35Z
---

# theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/refutation_review

[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/_index|..]]

[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/refutation_review/grade|grade]]: Grade of the L571 refutation-charge review by a separately spawned
fresh-context grader (Claude Opus 5.5): assignment, contract and
independence checks, verbatim-filing check, reruns of the author
evidence and the reviewer's legs, own re-derivations of the s = 1 and
x = 254 witnesses and the off-E transfer gap. Grade PASS on a verdict
of refuted-as-stated with part (v) proof defective; no tier asserted.

[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/refutation_review/grade_check.py|grade_check.py]]: ...

[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/refutation_review/grade_check_output.txt|grade_check_output.txt]]: ...

[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/refutation_review/report|report]]: Tier-1 refutation-charge whole-claim review of L571 on 2026-10-07 by a
fresh-context independent reviewer (Claude Opus 5.5). Attacks: exact
re-derivation of (i)-(iv), an independent leg at all 36 template cells,
literal-scope tests, and the off-E transfer of L167's closure. Verdict:
refuted-as-stated on two scope sentences, and part (v) proof defective
with its statement unresolved: it rests on L167 at tier 0.

[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/refutation_review/review_legs.py|review_legs.py]]: ...

[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/refutation_review/review_legs_output.txt|review_legs_output.txt]]: ...

***

**Files.**

- `report.md`: the reviewer's report; the refutation charge succeeds, with
  findings F1-F6 and the verdicts quoted below.
- `review_legs.py`: the reviewer's legs A-G (affine identity, unions and
  totals at all 36 cells, layer classes, the x = 254 witness, the per-window
  anchor sheet, twin transport, CRT shares); standard library, exact
  arithmetic, seeded.
- `review_legs_output.txt`: the output of `review_legs.py` on 2026-10-07,
  ending `FAILURES: none`.
- `grade.md`: the grade, PASS, with no tier asserted, and its five filing
  conditions.
- `grade_check.py`: the grader's spot checks (anchors by search over the
  word table, overlaps by complete-period scans, reads on a CLIMB layer);
  standard library, exact integers.
- `grade_check_output.txt`: the output of `grade_check.py` on 2026-10-07,
  ending `FAILURES: none`.

**Subject.** L571 as frozen on 2026-10-07: the `statement:` field of
`wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index.md` (the
card has no Conventions or Scope paragraphs),
`wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_proof.md`, the
evidence program
`wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/main.py`,
and the statement field and standing row of the premise L167; no library
sources. The reviewer read it through the commissioner's extraction; the
grader checked that the extraction equals the statement field and
`_proof.md` in the tree. The card body, its evidence index and the earlier
records under `evidence/verify/` were outside the subject.

**Filing.** The reviewer (fresh-context independent reviewer, Claude Opus
5.5) wrote the report during the blind cycle and returned it as text. The
commissioner filed it verbatim on 2026-10-07T21:38Z, before the grade; the
grader compared the filed `report.md` byte for byte with the returned text
and found them identical. `review_legs.py` and its output were written
during the review, before the report. The grader (separately spawned
fresh-context grader, Claude Opus 5.5) graded on 2026-10-07 and filed
`grade.md`, `grade_check.py` and `grade_check_output.txt`.

**Exposures.** The report discloses two: a directory listing of the L571
folder (file names and sizes only) and a `grep` of the L571 row of
`wiki/standing.md` cut to its first 60 characters (the id and the start of
the path, no tier or standing). The grade rules both immaterial by the
content test: every finding comes from the frozen text, and the earlier
records under `evidence/verify/` hold neither the s = 1 nor the x = 254
witness. The grade finds no independence breach.

**Verdict and grade.** The refutation charge succeeds. Part (ii) is
refuted as stated on the sentence "the K = 1 compound family is disjoint
from all four" (witness x = 254, in JUMP_X1 at K = 1, depth >= 7, and in
the compound family at depth t = 0); only the compound union at depth
>= T is disjoint. Part (iv) is refuted as stated on the sentence "the six
bijections are NOT the same map -- their all-ones anchors already differ"
(witness s = 1, where the six maps are one map); the anchors are pairwise
distinct exactly from s = 4. Part (v) is proof defective; statement
unresolved: it rests on L167 at tier 0 (F1) through an off-E closure that
L167's statement does not assert (F2), over a reading-set scope the
statement does not fix (F5); no counterexample is known. Parts (i), (iii)
and the rest of (ii) and (iv) survived. F6 records that three legs of
`evidence/main.py` cannot fail and that its docstring item 5 overstates
the disjointness coverage. Grade PASS; tier asserted: none.

**Dependency.** L167 read `proved`, tier 0, no stale mark in
`wiki/standing.md` at review and at grading on 2026-10-07, and reads so at
this filing.

**Reruns.** From the repository root:

```sh
python3 wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/refutation_review/review_legs.py
python3 wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/refutation_review/grade_check.py
```

Each exits 0 and ends `FAILURES: none`; at this filing both reproduced
their filed outputs exactly.
