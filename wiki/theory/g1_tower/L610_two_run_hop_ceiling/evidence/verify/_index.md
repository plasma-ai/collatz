---
name: theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify
desc: |
  Verification records for L610: keeper harness of the pre-repair batch review
  (refuted-as-stated: upper enclosure of c_M used for lower-bound conditions;
  Leg A certifies lower enclosures); refutation_review/ for 2026-10-07 text
  (PASS, tier 1 conditional on L591 (A.4),(C.2)); and refutation_review_2/ for
  2026-11-11T00:20:14Z text (PASS, tier-1 acceptance: outright for
  (0.1)-(0.3),(1.2),(2.3),C->T; else conditional on tier-0 L591
  (A.4),(C.2),(C.3)).
tags: []
sources: []
created: 2026-07-30T19:22:50Z
updated: 2026-12-09T05:59:14Z
---

# theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/_index|..]]

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/main.py|main.py]]: ...

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/_index|refutation_review/]]: Refutation-charge review of L610 as frozen on 2026-10-07: the reviewer's
report (refutation-failed, read as conditional on L591 (A.4) and (C.2);
five non-refuting findings) with its interval leg, and the grade (PASS,
tier 1 asserted with conditions) with the grader's own leg; reviewer and
grader are fresh-context sessions of Claude Opus 5.5.

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review_2/_index|refutation_review_2/]]: Independent refutation-charge whole-claim review of L610 frozen
2026-11-11T00:20:14Z (repaired after 2026-10-07 finding F1): reviewer's
report (refutation-failed; four wording points and E1-E6, none affecting
statement truth) with three legs; grade (PASS; tier-1 acceptance outright
for (0.1)-(0.3),(1.2),(2.3),C->T, else implication from tier-0 L591
(A.4),(C.2),(C.3)) with four checks; plus earlier VOID grade. Fresh-context
sessions; one grader exposure disclosed.

***

Exact rerun from this directory (the default runs all three legs):

```sh
python3 main.py --leg all --small-seed-max 750 --saturation-max-n 2000 \
  --max-raw-steps 50000 --max-anchor-hops 300
```

GREEN prints `RESULT PASS` with exit code 0, covering the boundary
family 2^N-1, 2^N-3, 2^N-5 for N in {64, 257, 1024, 2000}. The named
failing inputs — `--leg A --mutation gamma75` (the refuted 7.5e13
calibration), `--leg B --mutation carry-sign` (reverse the positive
Mersenne carry in (0.1)), `--leg C --mutation transfer-index` (advance
one rather than two charter indices at an odd T value) — each print
`RESULT FAIL` and exit nonzero. Every decision is an exact `int` or
`fractions.Fraction` comparison; no floating-point value enters a
decision.

Three things are filed here. `refutation_review_2/` is the record of the
refutation-charge whole-claim review of the statement as frozen at
2026-11-11T00:20:14Z, the current statement: verdict refutation-failed;
grade PASS, the acceptance on which L610 stands at tier 1, outright for the
exact displays (0.1)–(0.3) and (1.2), the equal-face bound (2.3) and the
C→T lemma, and for the rest only as an implication from L591 (A.4), (C.2)
and (C.3) as filed, L591 standing at tier 0 so that the antecedent is
unresolved; it also holds an earlier VOID grade of the same review, made
before the report was filed. Its filing page states the subject and its
snapshot, the findings, the independence facts with the grader's
disclosed exposure and ruling, the dependency reading and the rerun lines.
`refutation_review/` is the record of the refutation-charge review of the
statement as frozen on 2026-10-07: verdict refutation-failed, read as an
explicit conditional on L591 (A.4) and (C.2); grade PASS, tier 1 asserted
for that text, for the outright displays and for the rest as implications
from those clauses as they read on 2026-10-07. That text differs from the
current statement in §6's lists and the Lemma's smoothness bound (the F1
repair), so that record warrants no tier for the current statement. Its
filing page states the filing facts, the exposures with the grade's
ruling, and the rerun lines of the reviewer's and the grader's legs. The
keeper harness above belongs to the pass over the pre-repair card and
warrants nothing for the repaired statement.
