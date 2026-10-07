---
name: theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/grade
title: 'Grade: L9 (bad set structure) second refutation-charge review'
desc: |
  Grade of the second L9 refutation-charge review by a separately spawned
  fresh-context session (Claude Opus 5.5): the named report.md was never
  filed, so no subject, independence, restatement, checklist, weakest-step,
  attack or dependency part exists to grade. The grader reran the evidence
  and the reviewer's two orphaned scripts (all pass, four mutants caught)
  and re-derived parts (0)-(d) with no defect found. Grade VOID; no tier
  asserted.
tags: []
sources: []
created: 2026-10-07T20:12:02Z
updated: 2026-10-07T20:12:02Z
---

# Grade: L9 (bad set structure) second refutation-charge review

***

Grader: separately spawned fresh-context session, Claude Opus 5.5, distinct
from the claim's author and from the reviewer, given only the grading
assignment.

**Grade: VOID.** Tier asserted: **none.** The report this grade was commissioned
to grade does not exist. The report contract in `docs/verification.md` "Report
contract — void if any part is missing" therefore fails in every part. My own
checks below found no defect in the frozen statement or proof, but agreement
found by a grader does not replace a reviewer's report.

## What was graded

- Report named in the grading assignment:
  `wiki/theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/report.md`.
  It was absent when grading began at 2026-10-07T20:00Z, and it was still
  absent at 2026-10-07T20:11:49Z after a watch of more than ten minutes. The
  record folder held only `check.py` (written 13:56 local time, 19:56Z) and
  `mutants.py` (19:56Z). The folder itself last changed at 19:59Z, which is
  consistent with the reviewer removing a bytecode cache and filing nothing
  more. The scratch folder `tmp/review_L9/` held only the frozen extraction
  `subject.md`.
- Subject, frozen on 2026-10-07: the `statement:` field of
  `wiki/theory/g2_divergence/b1/L9_bad_set_structure/_index.md`,
  `wiki/theory/g2_divergence/b1/L9_bad_set_structure/_proof.md`, the evidence
  program `wiki/theory/g2_divergence/b1/L9_bad_set_structure/evidence/main.py`,
  and the library source
  `library/barina_2020_convergence_verification/_index.md` with its held PDF.
  The extraction is `tmp/review_L9/subject.md` (scratch, not a citation).
- Paths read by the grader: `tmp/review_L9/subject.md` (whole);
  `docs/verification.md` (whole); `docs/anatomy.md` section "Tiers";
  `.../evidence/main.py`, `.../evidence/verify/refutation_review_2/check.py`
  and `.../mutants.py` (whole); `library/barina_2020_convergence_verification/_index.md`
  and `historical_verification_scope.md` beside it (whole); the held PDF
  (all eight pages, as extracted text); the L9 card's front-matter keys only
  (`depends_on: []` and the `statement:` field, compared byte for byte with
  the extraction); `wiki/standing.md` row L9; and, for file shape only, the
  grade under
  `wiki/theory/g2_divergence/b1/L10_parity_words_above_floor/evidence/verify/refutation_review/`.
  No earlier L9 review or grade was read.

## Checks

### Assignment against the exclusions

The reviewer's assignment complies with `docs/verification.md` "Independence
and the assignment". It carries a refutation charge, the claim and its
in-statement convention, the frozen cut with its date, the full contract by
reference to the whole page, the durable home, the dependency-standing rule,
and a statement that this is a fresh blind cycle with no prior attacks given.
It excludes the card's standing text, tier, evidence index and earlier
reviews. The premise list "none" is correct: the frozen statement and proof
cite no `L<n>` row, the card's `depends_on` is empty, and the remarks name
Terras 1976 and Everett 1977 only as context that no step consumes. No
assignment defect.

### Report contract

| Part | Present |
| --- | --- |
| Subject block (role, independence facts, frozen paths and date, scope and convention, reasoning, code location and rerun instructions) | no |
| Independence section (separation, material allowed and read, subject unchanged, exposure) | no |
| (a) Restatement | no |
| (b) Checklist verdicts, item by item, including the Collatz 2-adic item | no |
| (c) Weakest steps | no |
| (d) Strongest attack | no |
| (e) Dependencies | no |
| Verdict word, spelled in full | no |

The docstring of `check.py` lists five computational legs and states rerun
instructions. It is not a report. It records no verdict, no independence facts
and no checklist, and nothing in it lets a reader decide whether the review
qualifies as independent.

### Reruns

From the worktree root on 2026-10-07:

- `.venv/bin/python wiki/theory/g2_divergence/b1/L9_bad_set_structure/evidence/main.py`:
  10 of 10 checks pass, exit 0, about 1.2 s.
- `python3 .../evidence/verify/refutation_review_2/check.py`: all eight legs
  pass, exit 0, about 1.7 s.
- `python3 .../evidence/verify/refutation_review_2/mutants.py`: four of four
  mutants caught, exit 0. This run wrote a `__pycache__/` folder into the
  record folder; I removed it, so the folder holds only the reviewer's two
  scripts and this grade.

## Re-derivations

These are the grader's own checks of the frozen text. They support no tier,
since there is no report for them to confirm.

- **(0) Map bridge.** For odd n, C(n) = 3n + 1 is even and C(C(n)) = T(n). So
  the C-orbit is the T-orbit with 3m + 1 inserted after each odd value m. (i)
  and (ii) follow, since every inserted value is even and 1 is odd. For (iii)
  the word "dips" is not defined. Under the reading "some orbit value at index
  k >= 0 is <= x" the proof's argument (m < 3m + 1 <= x) is complete. Under
  the reading k >= 1, the proof's argument fails when m = n sits at index 0,
  but the claim still holds: the C-value after 3m + 1 is T(m) = (3m + 1)/2,
  a T-value at index >= 1 below x. Clause (iii) is not used by (d), which uses
  only (i) and (ii). `check.py` leg 1 tests both readings. Syracuse: the T-orbit
  of odd n has infinitely many odd values, since halving a positive even value
  reaches an odd value in finitely many steps, and those odd values are the
  Syr-orbit in order. So B on odd n is Syr-defined.
- **(a) Forward closure.** The orbit of C^k(n) is a tail of the orbit of n.
  For n > 1, the orbit of n is n followed by the orbit of C(n), and n is not 1.
  Correct.
- **(b) Floor.** The held PDF, Section 5 (printed pages 6-7), reports that the
  project verified the conjecture "for all numbers below 2^68". Sections 1 and
  3 define the conjecture as reaching the cycle through 1 under C. Section 2
  defines the per-start test as descent below n. Either reading gives every
  1 <= n < 2^68 reaching 1: directly, or by strong induction from descent with
  n = 1 as a trivial base. The endpoint 2^68 reaches 1 by 68 halvings. The
  floor is cited only as base-case coverage of [1, V], so the checklist mode
  "finite verification cited as more than base-case coverage" is not
  triggered. It remains a literature input of a reported computation that no
  repository record re-runs; the statement says so.
- **(c) Decomposition.** A repeat C^i(n) = C^j(n) with i < j makes the orbit
  eventually periodic, so distinct values and eventual periodicity are
  exclusive and exhaustive. A cycle through 1 is 1 -> 4 -> 2 -> 1, so a
  B-element's cycle avoids 1; its members lie in B by (a) and exceed V by (b).
  Distinct values force C^k(n) -> infinity, since each of 1..M is visited at
  most once. Correct.
- **(d) Orbit minimum and S_V.** The minimum is attained in both cases. Every
  C^k(m) and, by (0)(i), every T^k(m) is an orbit value of n and so >= m,
  giving sigma_C(m) = sigma_T(m) = infinity. For S_V within B: if m > V is not
  in B, its T-orbit reaches 1 at some index k >= 1 (m is not 1), and 1 < m
  contradicts sigma_T(m) = infinity. For the predecessor-tree union: if
  C^j(n) = m with m in S_V, then a visit to 1 before step j would force m into
  {1, 2, 4}, below V. Correct. The guard m > V is needed, since
  sigma_T(1) = infinity and 1 is not in B (`check.py` leg 5).
- **(e) Dependencies.** None are consumed, so this part is vacuous for this
  claim.

## Grade and conditions

**VOID.** Tier asserted: **none.** The report is missing, so no part of the
contract is met and no independence record exists. The retained scripts are
runnable and their legs can fail (the mutants show this), but they cannot carry
a tier on their own. No defect was found in the frozen statement or proof, so
this grade records no refutation and no proof defect. The claim's standing is
whatever its other retained records warrant. This record adds nothing to it.

Filing conditions:

1. A tier from this cycle needs a filed report that meets the whole contract
   and a fresh grade of it. A report written after this grade must say when it
   was written. It must not be presented as the report graded here.
2. Otherwise, commission a fresh blind review of the statement frozen on
   2026-10-07. The orphaned `check.py` and `mutants.py` may stay as retained
   independent checks if the record's index page says that no report
   accompanies them.
3. The integrator should not cite this grade as acceptance on the card. If the
   card cites it at all, it should say that the cycle was voided for a missing
   report.
