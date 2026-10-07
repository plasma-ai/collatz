---
name: theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review_2/grade
title: L22 grade, second cycle
desc: |
  Grade of the second L22 refutation-charge review by a separately spawned
  fresh-context grader (Claude Opus 5.5): assignment checked against the
  exclusions, author evidence and the reviewer's retained leg rerun, the
  load-bearing steps re-derived with a grader leg; grade VOID because no
  report was filed in the record folder, so no report-contract part is
  present. No tier asserted.
tags: []
sources: []
created: 2026-10-07T20:30:26Z
updated: 2026-10-07T20:30:26Z
---

# L22 grade, second cycle

***

- **Grader:** separately spawned fresh-context session, Claude Opus 5.5; not
  the author of L22, L20 or L21, not a collaborator on them, and not the
  reviewer; given only this grading assignment.
- **Report graded:** the assignment names
  `wiki/theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review_2/report.md`.
  No such file exists. On 2026-10-07, checked at 20:27Z, 20:29Z and again
  immediately before this grade was written, the record folder held only
  `_index.md` (a generated stub whose descriptions are `...`) and
  `whole_number_route.py`.
- **Subject:** L22 as frozen on 2026-10-07: the `statement:` field of
  `wiki/theory/models_computation/L22_sigma_chi_agreement/_index.md`,
  `wiki/theory/models_computation/L22_sigma_chi_agreement/_proof.md`, the
  evidence program
  `wiki/theory/models_computation/L22_sigma_chi_agreement/evidence/main.py`,
  the statement fields of L20 and L21 and their `wiki/standing.md` rows, no
  library sources; carried in the commissioner's extraction
  `tmp/review_L22/subject.md` (ignored scratch, not a durable citation).
- **Review kind:** refutation-charge whole-claim review seeking tier 1, a fresh
  blind cycle on a repaired statement. No Lean declaration is in question.

## Grade: VOID

## Tier asserted: none

`docs/verification.md` "Report contract — void if any part is missing"
requires a subject block, an independence section, and parts (a) through (e),
and "Grading and claim standing" requires the grader to check the entire
report contract and independence record before any promotion. No report was
filed, so none of these parts exists, the verdict (refutation-failed or
refuted-as-stated) is unrecorded, and the reviewer's independence facts (what
was read, whether the subject stayed frozen, whether any excluded material
was seen) are unrecorded. Agreement of my own checks with the author's
evidence cannot cure a missing report. This grade warrants no tier for L22.

## 1. Contract check

| Contract part | Present |
| --- | --- |
| Subject block (role, independence facts, frozen paths and date, scope, code and rerun instructions) | No report; only the docstring of `whole_number_route.py` gives a route and rerun line |
| Independence section | No |
| (a) Restatement | No |
| (b) Checklist verdicts, every canonical mode, named pattern and the 2-adic item | No |
| (c) Weakest steps | No |
| (d) Strongest attack | No |
| (e) Dependencies with the reading used | No |
| Verdict spelled in full | No |

The retained leg `whole_number_route.py` is the only reviewer output. It is
a runnable, structurally distinct computation, but a leg is not a report: it
records no attacks on the proof's reasoning, no checklist verdicts and no
independence facts.

## 2. Assignment and independence check

- **Assignment against the exclusions.** The assignment carries a refutation
  charge, the exact statement with its in-statement convention
  (`[map: shortcut T]`), the consumed rows L20 and L21 with an instruction to
  re-derive them, the frozen subject by path and date, the whole contract, the
  durable home, the dependency check at filing, and states that this is a
  single claim and a fresh blind cycle with no prior attacks supplied. It
  excludes the card's Standing, Status, History and Roadmap text, its tier,
  the evidence index and every earlier review. I found no excluded material in
  it.
- **Extraction against the tree.** The extraction's statement field equals
  the card's `statement:` field (whitespace-normalized) and its proof section
  equals the body of `_proof.md`, both as they stand on 2026-10-07. It
  carries the statement fields and standing rows of L20 and L21 and nothing
  from the card's standing text.
- **Premise list.** Re-derived from the frozen bytes: the proof consumes L20
  (its proof page, Steps 0-2: the affine prefix identity with rho >= 0, the
  Terras bijection, and the threshold form n d_p > rho_p) and L21 (ii) (the
  Beatty dip levels). The commissioner's list L20, L21 is complete. The proof
  cites L20's proof page rather than its statement field; the facts cited are
  elementary and re-derived below.
- **Reviewer independence.** Cannot be assessed: with no report there is no
  record of what the reviewer read, received or searched.

## 3. Reruns

All from the repository root of the worktree on 2026-10-07, each exit 0.

- Author evidence `evidence/main.py --quick`: 10 checks, `ALL CHECKS PASS`,
  0.18 s. Full: 12 checks, `ALL CHECKS PASS`, 5.9 s, including the total of
  1,166,059 classes, zero violations, minimum margins 2, 4, 43,253,760 and
  24,159,191,040 at j = 1, 2, 18, 29, the unique tight point (2, 1 mod 4), the
  scan sigma = chi for 1 < n <= 2^20, and both mutation probes. The
  stated runtimes match.
- Reviewer leg `whole_number_route.py --quick` (J = 20) and full (J = 30,
  34 s): `ALL CHECKS PASS`. At J = 30 it scans every n in [1, 2^30] under the
  literal map, finds n = 1 as the only non-descending n (margin 0), the 19
  Beatty levels, 1,166,059 classes, per-level counts equal to the (j, a) DP,
  minimum margins 438,272 at j = 12, 303,104 at j = 13 and 24,159,191,040 at
  j = 29, and #{n : chi(n) > 20} = 27,328 * 2^10. Per-level minima are also
  non-monotone at j = 26, 27 (23,756,537,856 then 939,524,096), consistent
  with the proof's "not monotone in j".
- Grader leg `grader_check.py` (this folder; pure Python; for each residue
  r mod 2^j, j <= 22, iterates T on the representative, reads (a, rho, d)
  from the orbit, and checks each margin against a direct computation of
  T^j(n_min)): `ALL CHECKS PASS`; counts and minima agree with both programs
  at every level <= 21; the only tight class is 1 mod 4 at level 2.

## 4. Re-derivations

- **Affine form and Step 1.** By induction T^i(n) = (3^{a_i} n + rho_i)/2^i
  with rho_0 = 0, rho_{i+1} = rho_i on an even step and 3 rho_i + 2^i on an
  odd step, so rho_i >= 0. If chi(n) = j, then 3^{a_i} > 2^i for 1 <= i < j
  (equality 3^a = 2^i is impossible for i >= 1), so T^i(n) > n and
  sigma(n) >= chi(n).
- **Step 2.** All members of a class mod 2^j share the first j parities, hence
  (a_p, rho_p). T^j(n) < n iff 3^{a_p} n + rho_p < 2^j n iff n d_p > rho_p,
  and d_p > 0 at a dip; the margin n d_p - rho_p = 2^j (n - T^j(n)) is
  strictly increasing in n, so positivity at the least member exceeding 1
  covers every member exceeding 1.
- **Step 4.** For n > 1 with chi(n) = j <= 30, n's class mod 2^j first dips
  at level j and is one of the audited classes, so T^j(n) < n and
  sigma(n) <= j; with Step 1, sigma(n) = chi(n).
- **Beatty levels.** bitlength(3^a) for a = 0..18 is exactly
  {1, 2, 4, 5, 7, 8, 10, 12, 13, 15, 16, 18, 20, 21, 23, 24, 26, 27, 29}, and
  3^19 has 31 bits, so 19 levels lie in range.
- **Context sentence.** If sigma = chi held for all n > 1, the least element m
  of a nontrivial cycle of period p would satisfy 2^p m = 3^a m + rho with
  rho > 0, so 3^a < 2^p, chi(m) <= p finite while sigma(m) is infinite; the
  claimed implication to no nontrivial positive cycles holds.

I found no defect in the statement or the proof. That finding is the
grader's and does not stand in for the missing review: a tier-1 warrant needs
a filed report that exhibits serious attacks under the full contract.

## 5. Dependency standing

As of 2026-10-07, `wiki/standing.md` reads
`| L20 | dk exactly regular | models_computation | proved | 1 |  |` and
`| L21 | fixed level obstruction | models_computation | proved | 1 |  |`:
both at tier 1 with no stale mark. Part (e) would be met at this reading;
it is moot under a VOID grade.

## 6. Conditions

1. This record warrants no tier for L22, and the card must not cite it as an
   acceptance.
2. A tier-1 warrant for the statement as frozen on 2026-10-07 needs a
   complete report under the full contract, with its independence record, and
   a fresh grade by a grader distinct from author and reviewer. If the
   reviewer's report is filed later in this folder, it must be graded anew;
   this grade does not carry over to it. If the reviewer's context cannot be
   accounted for, commission a fresh blind reviewer.
3. The folder's `_index.md` stub (descriptions `...`) must describe its
   files, including this grade and `grader_check.py`, before the record is
   filed.

## Grader independence facts

Read: the assignment, `tmp/review_L22/subject.md`, `evidence/main.py`, the
record folder's `_index.md` and `whole_number_route.py`,
`docs/verification.md` in full, `docs/anatomy.md` "Tiers", the L20, L21
and L22 rows of `wiki/standing.md`, the L22 card's `statement:` field and
`_proof.md` (to compare with the extraction), and an earlier grade on
another claim (L21) for format only. Not read: any earlier review or grade of
L22. Wrote only `grade.md` and `grader_check.py` in this folder. Received
no messages; delegated nothing.
