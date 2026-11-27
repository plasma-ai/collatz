---
name: theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4/void_grade
title: 'Grade: refutation-charge whole-claim review of L335'
desc: |
  An earlier grade of this record, made before report.md was filed, by a
  fresh-context grader (Claude Opus 5.5): grade VOID because the report was
  missing, verdict none filed, no tier accepted. Its reruns of the legs and
  the author evidence passed, its own census found no defect, and its
  dependency readings are recorded for a later grade.
tags: []
sources: []
created: 2026-11-11T02:59:46Z
updated: 2026-11-11T02:59:46Z
---

# Grade: refutation-charge whole-claim review of L335

**Grade: VOID.** The reviewer's record contains no report. **Verdict: none
filed.** The record carries none of the three verdicts: refutation-failed,
refuted-as-stated, or proof defective; statement unresolved. **Tier 1 is not
accepted** on this record.

## Grader

Role: grader of the refutation-charge whole-claim review of L335. This is a
fresh-context session (Claude Opus 5.5). It is distinct from the claim's author,
from anyone who helped construct the claim, from the preparer who built the
assignment, and from the reviewer. It received only its own grading assignment.
As its assignment required, it did not read any earlier review or grade of L335,
or the card's own standing text. It did not read the claim card's body or tier.
It discussed the mathematics with no one.

## What was graded

- **The record:** the reviewer's folder `review/` in the commission folder,
  to be filed as
  `wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4/`.
  At grading it held three legs with their recorded outputs
  (`leg1_circle_complexity.py`, `leg2_block_census.py`,
  `leg3_counts_certificates.py`, each with `.out`) and the scratch folder
  `tmp/`, which is not filed. It held no `report.md`.
- **The reviewer's subject:**
  `wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index.md`
  (statement field), `_proof.md`, `evidence/main.py` and `evidence/_index.md`
  (less the cut), the statement fields of L325, L327, L329 and L330, their
  `wiki/standing.md` rows, and `tools/core/harness.py`, `tools/core/maps.py`
  and `tools/core/dyadic.py`. All are as frozen at 2026-11-11T00:28:46Z.
- **The contract:** `docs/verification.md`, `docs/anatomy.md` and
  `docs/approach_vetting.md` as frozen at 2026-11-11T00:28:46Z.
- **Date of grading:** 2026-11-11 (UTC).

## Why the grade is VOID

The section "Report contract — void if any part is missing" of
`docs/verification.md` requires a report. That report needs a subject block, an
independence section, and parts (a) to (e). Assignment section 5 names the file
that holds it: `review/report.md`. That file does not exist. I checked at
01:38, 01:40, 01:47 and 01:50 UTC on 2026-11-11. The record's last file was
written at 01:36:35 UTC.

| Contract part | In the record |
| --- | --- |
| Subject block (role, independence facts, frozen paths and date, scope and convention, reasoning, rerun instructions) | missing. Each leg's header names the subject paths, the frozen time and "fresh-context refutation-charge reviewer", but no report holds the block |
| Independence section | missing |
| (a) Restatement | missing |
| (b) Checklist verdicts (seven canonical modes, the Collatz 2-adic item, twelve named patterns) | missing. Silence is not a verdict |
| (c) Weakest steps re-derived | missing |
| (d) Strongest attack | missing |
| (e) Dependencies with the readings assignment section 6 requires | missing |
| Verdict | missing |

The legs cannot stand in for these parts. The contract says, "A conclusion
needs more than agreement with an author's output. Preserve the independent
mathematical attacks and reasoning." It also says that missing attacks
"cannot be cured by agreement with the author". The legs hold computations.
They hold no reasoning, no checklist rulings and no attack account.

## What this record warrants

- **Not refutation-failed.** No report and no verdict were filed.
- **Not refuted-as-stated.** The record holds no counterexample or disproof.
  Every leg passes, and I reran each one (below).
- **Not proof defective; statement unresolved.** The record names no defect in
  the supplied proof.

The record therefore changes nothing about L335's standing. The claim keeps
whatever standing the tree warranted without this record.

## Assignment check: no assignment defect found

- **Exclusions.** The assignment supplies the frozen statement, proof and
  evidence, without `evidence/verify/` and without the sentence about an earlier
  review. It also supplies the premise statement fields, the premise standing
  rows and the contract text. It supplies no author narrative, plans or
  verdicts. It does disclose four operational facts. The filing path ends in
  `refutation_review_4`, so earlier records exist. Section 3.1 says the pinned
  commit changed the statement field. Section 3.3 says one removed sentence
  recounted an earlier review. Section 6 says reviews of L325 and L329 are
  under way. None of these carries mathematical content or a verdict, and none
  points an attack in a direction. I rule them immaterial.
- **Statement.** The statement quoted in the assignment equals the frozen
  statement field byte for byte (check A1).
- **Contract text.** Appendices A and B (the report contract and the audit
  checklist with the Collatz item) occur byte for byte in the pinned
  `docs/verification.md`. Every paragraph of Appendix C occurs in its named
  pinned document. One exception differs only in line wrapping: the C.6
  sentence beginning "Orbit ensembles can reuse...", which renders the same
  (check A2).
- **Consumed rows.** The frozen statement field, `_proof.md` and
  `evidence/main.py` cite exactly L325, L327, L329 and L330 by number, plus
  L335 itself and the GUARD's token "L3". This matches the list in
  assignment section 2.3 (check A3). The proof consumes one result it does not
  cite by number: Lemma T (Terras). The proof imports it as L329(c), so the
  list covers it.
- **Shim.** `run/tools/` re-exports only `Checker`, `evidence_parser` and
  `syr_step` from the subject copies. I checked the preparer's import-identity
  claim with `git show` at the pinned revision. The package init imports
  `tools.core` last. Inside `tools.core`, `harness` and `maps` are star-imported.
  Every module imported after them defines an `__all__` that omits all three
  names. So the three names resolve to the objects that the subject copies
  define.
- **Subject unchanged.** The whole-kept subject files hash to the source blobs
  listed in the manifest. All twelve subject files are byte-identical to the
  reviewer's own hashing at the start of the review.

## Independence record

There is none, because the report is absent. The files show the following.
The legs use only the standard library and import nothing from the subject or
the shim. They name the subject by path and frozen time, with no commit id. The
scratch shows `git hash-object` on subject files, which section 3.1 permits.
Nothing in the files shows exposure to excluded material. Still, only the
reviewer's own independence section can establish what was read. Nothing
replaces it.

## Reruns

Every program ran at nice 10 on byte-identical copies inside the grade folder.

- **Subject evidence**, using the run line in assignment section 3.4 through
  the shim: `--quick` passed 20 of 20 and the full run passed 20 of 20, both
  with exit 0. Each took about 0.2 s, which matches the documented
  "~0.2 s (--quick), ~0.3 s (full)". The evidence page says "both modes cover
  every check". That holds: both modes run all 20 checks, and quick mode uses
  smaller ranges. Outputs: `rerun/subject_main_quick.out`,
  `rerun/subject_main_full.out`.
- **Reviewer's legs**, run in full: all three exit 0, and each output equals
  the recorded `.out` byte for byte. The quick modes of legs 1 and 2 also
  pass. Runtimes were 1.4 s, 29 s and 10.6 s, against the stated "about
  1.5 s", "about 35 s" and "about 10 s". Leg 2's built-in negative controls
  NC1 to NC3 pass.
- **Reviewer's mutants** (scratch only):
  - mut1 closes the letter boundary on the right. It fails B4 and D.
  - mut3 removes the low-branch preimages. It fails check 5.
  - mut4 divides the law's main term by 3. It fails 6a.
  - mut2 shrinks the low-branch preimage window to [2^j, gamma_j - 1). It
    **passes** in both modes. Check M1 shows why. The mutation first changes a
    chain point at depth 5 (j = 3, 4), 29 (j = 8), 42 (j = 5) and 61 (j = 6).
    Leg 2 only builds chains up to length max dwell <= L*(j) - 1, so the
    mutation never touches its range. mut2 is inert there and says nothing
    about check 5 either way. mut3 does show that check 5 can fail.

## Grader's own tests

`grade_checks.py` exits 0 (output in `grade_checks.out`). Its census uses a
third primitive, plain T-steps with no 2-adic valuation and no Syracuse step.
On every full block j = 2..20 (1,048,574 odd points) it confirms the following
with exact arithmetic:

- the (c) law, at every L;
- (d), H_j <= L*(j);
- the (e) census-mass bound, for every 2 <= L_0 < L*(j).

A negative control fails as it should: the (c) bound divided by 3 is
violated. The census's maximum dwell matches leg 2's table at every j. The
check also rebuilds the seven-point set by hand from the case analysis, and
the 13/12 certificate by a different split (exact partial sum to j = 100, then
a tail from L*(j) <= (2/3)(j+1) + 5/3). The resulting bracket is 0.3485 to
0.3552.

I re-derived the three weakest steps of the supplied proof and found no
defect:

1. **The (c) per-arc count.** Take odd x in B_j with dwell >= L. Its first
   L - 1 steps follow f with letters equal to v. This is (a)(iv), from L329(a)
   plus b_j < gamma_j <= b_j + 1. On each half-open arc of the complement of
   S_{L-1}, the length-(L-1) itinerary is constant, because every letter
   change or jump of f^i is a pullback of gamma_j or the seam. So all counted
   x in one arc share one word w and one parity vector of length E_w. By
   Lemma T they lie in one class mod 2^{E_w}.

   Every f-itinerary avoids 11. The low image starts at (3 2^j + 1)/2, which
   is above gamma_j because 9 2^j + 3 > 8 2^j - 2. So E_w >= E_min(L). There
   are at most L arcs, and their lengths sum to 2^j. That gives the bound
   2^{j-E_min(L)} + L.
2. **The (e) layer sum.** Each x in X adds L_0 + #{L : L_0 < L <= dwell}.
   Bound |X| by N(L_0) and each layer by N(L). The tails follow from the
   parity split of E_min. delta'(5) = 5/64 + 5/448 = 5/56.
3. **The (c) comparison.** For L >= 6, the new law is smaller as soon as
   W(L-1) >= L + 1. For m >= 5 the recurrence gives
   W(m+1) - W(m) = W(m-4) >= 2. For L <= 5, exactly the seven named points
   remain.

The following observations are not defects. A valid report should rule on
each.

- At j = 0 (mod 6), gamma_j has the in-block preimage (2^{j+4} - 7)/9. For
  example, at j = 6, 113 -> 85 = gamma_6. So gamma_j can be the last point of
  a run. The statement says gamma_j is "never internal to any run", which is
  true if it means gamma_j never has an in-block successor.
- In (a)(iv), the restriction "x != gamma_j" is not needed. The equivalence
  also holds at gamma_j.
- dwell_j would be infinite at a point of an in-block cycle. No clause's proof
  needs dwell to be finite. Leg 2 found no in-block cycle for j <= 24, and my
  census found none for j <= 20.
- Clause (g) is fenced as "EXPLORATORY ... not theorem content", yet it
  contains a forcing phrase: "mass mu_j forces non-hover dwells <=
  c log(1/mu_j)". It still needs a ruling under "Consequence sentences are
  claim surfaces".

"Verifier quotations are claims" is a check that graders make. I did not make
it, because my assignment excludes the card's standing text.

**This grade must not be supplied to any blind reviewer of L335 before that
reviewer files a verdict.**

## Dependency standing, recorded for a later grade

I read the live rows from `wiki/standing.md` on the default branch at
2026-11-11T01:39:42Z:

| Row | Live tier | Frozen tier |
| --- | --- | --- |
| L325 | 1 | 0 |
| L327 | 0 | 0 |
| L329 | 1 | 0 |
| L330 | 1 | 1 |

None of these rows carries a stale mark.

The live default-branch statement fields of L325 and L329 differ from the
frozen ones, in L325(e) and L329(f) only. L335 consumes neither clause. The
fields of L327 and L330 are unchanged.

In my reading, the following are load-bearing:

- L329(a), the letter dichotomy;
- L329(b), the no-11 exclusion;
- L329(c), Lemma T;
- L325(a), that a divergent orbit has distinct values. The orbit corollary of
  (c) and the count in (f) use it.

The following are comparisons, fences or terminology, not premises:

- L330(e);
- L327(c), which appears only in a FENCES sentence;
- L325(c)(5);
- L329(d) and L329(e). L329(e) only defines "hover run", which is well-defined
  without any assertion of L329.

Part (e) under each reading:

- **Live reading:** passes. Caveat: the live tier-1 rows of L325 and L329
  belong to the default-branch texts. The clauses L335 consumes are textually
  identical in those texts.
- **Pinned reading:** fails, because L325 and L329 are at tier 0 and are
  load-bearing.
- **Prospective reading:** passes.

None of these readings is exercised here, because the record is void.

## Condition for a tier

A tier needs a valid report on this same assignment, which has no defect, and
then a fresh grade. There are two routes:

- The reviewer completes `review/report.md` in its own isolated context, and
  nothing from this grade reaches it.
- A fresh reviewer runs from this assignment. In that case this void record's
  legs are not supplied to the new reviewer, except as explicit prior-cycle
  material in a second-cycle commission.

## Problems

- The report is missing, and that alone voids the record.
- Process slip on my part: I first wrote three scratch files to a scratch
  folder outside the repository, the pinned docs and a list of subject
  hashes. I then moved them into `tmp/` here. This had no effect on any
  content.
- The reviewer's mutant 2 is inert on leg 2's range (see Reruns).

## Files

- `grade.md`: this grade.
- `grade_checks.py` and `grade_checks.out`: the grader's checks and their
  output.
- `rerun/`: rerun outputs of the subject evidence, the three legs and the four
  mutants.
- `tmp/`: scratch, not to be filed. It holds the pinned docs, the extracted
  statement fields, copies of the code that was run, and the subject hash list.

Rerun from the commission folder, with the three docs as frozen at
2026-11-11T00:28:46Z placed in a folder `<docs>`:

    PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 -I grade/grade_checks.py . <docs>

It takes about 1 s. An optional third argument sets the census range J
(default 20).
