---
name: theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_2/void_grade
title: 'Grade: refutation-charge whole-claim review of L329'
desc: |
  The earlier grade of the L329 refutation-charge review, made before
  the reviewer's report was filed, by a fresh-context session (Claude Opus
  5.5): grade VOID for the missing report, no verdict and no tier
  warranted; the assignment and the extraction found sound, with the
  grader's own forward checks and the points a valid report had to
  settle.
tags: []
sources: []
created: 2026-11-11T02:55:00Z
updated: 2026-11-11T02:55:00Z
---

# Grade: refutation-charge whole-claim review of L329

**Grade: VOID.**

**Verdict: none filed.** The record carries no verdict. It has none of
**refutation-failed**, **refuted-as-stated** or **proof defective; statement
unresolved**.

**Tier: this record warrants none.** A void report does not warrant a tier. It
records no defect in L329 either, so it gives no ground to mark the claim
refuted, unresolved or stale.

## Grader

The grader is a fresh-context session (Claude Opus 5.5). It is distinct from
L329's author, from the preparer who built the assignment and extraction, and
from the reviewer. It had no contact with any of them. It received only its
own grading assignment. It did not read earlier reviews or grades of L329, and
it did not read the card's Standing text. The grading was done on 2026-11-11
(UTC), from 01:40Z to 01:55Z.

## What was graded

- **Assignment:** `assignment.md` in the commissioning folder (not filed).
- **Frozen subject:** the extraction under `subject/`. It holds these
  repository-relative paths as they stood when frozen on 2026-11-11 at
  00:27:37Z:
  - `wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index.md`
    (statement field and scope paragraph);
  - `.../_proof.md`;
  - `.../evidence/_index.md` (excerpt);
  - `.../evidence/main.py`;
  - `tools/core/harness.py`, `tools/core/maps.py`, `tools/core/dyadic.py`;
  - the statement fields of L320 and L325;
  - their rows in `wiki/standing.md`.
- **Review record:** the folder `review/`, to be filed under
  `wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_2/`.
- **Report:** `review/report.md` is the report the assignment requires (section
  5) and the record's index lists. **It does not exist.**

## Why the grade is VOID

The report contract (`docs/verification.md`, "Report contract — void if any
part is missing") requires the following:

- a subject block;
- an independence section;
- parts (a) restatement, (b) checklist verdicts, (c) weakest steps,
  (d) strongest attack and (e) dependencies;
- a verdict.

The record has none of these.

1. **The report is absent.** `review/_index.md` describes `report.md` as "the
   review report (subject, independence, parts (a) to (e), findings,
   verdict)". No such file exists, in `review/` or anywhere under the L329
   folder. The reviewer last wrote to `review/` at 01:38:29Z. The grader
   checked for the file at 01:40Z and 01:47Z, then watched for it until
   01:54:59Z. It never appeared. What `review/` holds is
   seven legs, one asset, the index and scratch under `review/tmp/`.
2. **Independence cannot be established.** No independence section exists.
   The record does not say what the reviewer read, whether the frozen subject
   stayed unchanged, or whether any excluded material reached the reviewer. So
   the grader can neither confirm independence nor rule on any exposure.
3. **The legs cannot stand in for the report.** The contract asks for the
   reasoning behind a conclusion, not just checks that agree with the author's
   output. The legs contain no restatement, no item-by-item checklist
   verdicts, no re-derived weakest steps and no dependency reading. Above all,
   they contain no verdict. Because the record names no verdict, the grader
   does not infer one.

## Assignment check

The grader found no defect in the assignment. A repaired assignment is not
needed, only a valid report.

- **Extraction.** Every file in `subject/MANIFEST.tsv` was checked against the
  pinned revision, reading the repository only through `git show`.
  - Each listed blob id matches the revision's bytes.
  - The four verbatim files are byte-identical to their sources.
  - The six excerpts equal exactly their listed line ranges.
  - Check: `check_extraction.py` with output `check_extraction.out`.
- **The seven items of "Independence and the assignment".**
  - Item 1: the refutation charge is present.
  - Item 2: the statement quoted in section 2.1 equals the extracted statement
    field. The frozen claim bytes (statement, scope paragraph, proof, evidence
    index, evidence code) cite exactly L320 and L325, as section 2.3 lists.
  - Item 3: the subject paths, freeze date and time, and revision are given.
  - Item 4: the checklist and contract blocks of section 4 are verbatim copies
    of their stated source lines. So is the exclusions block.
  - Item 5: the durable home is given.
  - Item 6: the dependency commands are given.
  - Item 7 is correctly marked not applicable.
  - Check: `check_assignment.py` with output `check_assignment.out`.
- **The cut.** It omits the card's other front-matter fields, its Standing and
  history text, `evidence/verify/` and the index line that recounts it, as the
  rule requires. The grader read the headings of the cut body sections. It also
  read one paragraph, "Statement notes (fidelity)", to judge whether the cut
  dropped convention material. It did not. That paragraph is neither a
  Conventions nor a Scope paragraph. Its substance (the per-class count kept
  as stated and the clause (f) wording) also appears in the frozen proof and
  statement.
- **Exclusions.** The assignment supplies no author narrative, sibling verdict
  or earlier review material.

## Reruns

The grader reran everything at nice 10, from copies inside this folder.

- **Copies.** The legs and asset were copied into `rerun/review_legs/`, and
  each copy was confirmed byte-identical to its original.
- **Reviewer's legs.** All seven exit 0. Leg 5 ran with its scratch directory
  inside this folder. The outputs are in `rerun/*.out`.
  - Run times in seconds: leg 1 took 3, leg 2 took 1, leg 3 took 1, leg 4
    under 1, leg 5 about 1, leg 6 under 1, leg 7 took 7. Each matches its
    docstring.
  - The reviewer's asset `review/assets/dwell_census.tsv` agrees with leg 3's
    recomputation. It also agrees with the grader's own forward count for
    j = 2..21 (below).
- **The author's `evidence/main.py`.** Run through the preparer's shim, it
  exits 0 with `ALL CHECKS PASS (21 checks)` under `--quick` and
  `(22 checks)` in full mode. See `rerun/author_main_quick.out` and
  `rerun/author_main_full.out`.
- **The evidence index's verbatim line** (`uv run --no-sync python ...` from
  the repository root) was **not run**. It needs the project environment.
  That environment requires the network, or writes to the shared uv cache
  outside this folder, and both were outside the grading assignment.
  - In its place, the grader rebuilt the pinned revision's whole `tools`
    package from `git show`.
  - It confirmed that `Checker`, `evidence_parser` and `syr_step` are each
    defined exactly once in that package, in modules byte-identical to the
    subject's verbatim copies.
  - So the shim binds the same objects that the real package would.
  - Check: `snapshot_tools.py` with output `snapshot_tools.out`. The rebuilt
    tree is in `repo_snapshot/`.
  - The verbatim line itself remains to be run from a repository checkout.

## Grader's own checks of the weakest steps

`grader_checks.py` (output `grader_checks.out`) takes its own route. It
iterates the T-map forward (not the Syracuse map) from every odd start in
B_j, for j = 2..21. All checks pass. It confirms the following:

- **Enumeration:** all 2^(j-1) starts are enumerated.
- **(b):** in-block letters are only 1 and 2, with no 11 and no 222. Each
  run's internal T-length equals its v-sum E.
- **(c):** N_j(L) ≤ W(L-1) max(1, 2^(j+1-E_min(L))) for every L ≥ 2.
- **(d), per-L form:** the geometric bound holds in the sub-modulus regime.
- **(d), block mass:** 2^-j M_j(L_0) ≤ delta(L_0) for L_0 = 0..30. This is
  checked in the global per-start form, which bounds every distinct-values
  orbit.
- **(e):** the hover count is at most W(L*(j)-1). It is 0 in this range.
- **Census:** the scope paragraph's datum, max dwell 8, 8, 9, 10, 11 for
  j = 12..16, is reproduced.
- **GUARD:** the region-forced real map sends B_j into itself, so the GUARD's
  "infinite words exist at every phase" holds for this corridor without L320.

A note on the grader's own code: a first version of `grader_checks.py`
included a mis-specified check of the grader's own. It summed forward dwell
over all starts and compared the sum with an orbit-level bound. The check was
replaced with the correct per-orbit argument, written in the script. The
subject was not involved.

The grader also re-derived these steps by hand and found no gap:

- the two-parity complement identity of (a);
- the no-11 and no-222 cross-multiplications of (b);
- the a and b maxima and the E bracket;
- Lemma T (well-definedness, injectivity on the two lifts, counting);
- the word-to-parity-vector pinning, and R_j(L) ≤ N_j(L) (distinct runs have
  distinct entries, and a run's dwell is its entry's forward dwell);
- the (d) chain W(m) 2^(j+1-m-floor(m/2)) ≤ 2^(j+5/2) q^m with
  q^2 = 2/9;
- the Abel step and q/(1-q) < 1;
- the closed forms delta(10) = 1408/3^9, delta(15)^2 = 2^27/3^28 and
  delta(20) = 86016/3^19;
- L*(j) - 1 ≤ (2/3)(j+1) + 1 (the stated +2 is safe);
- 2^79 < 3^50;
- the greedy fence of (f).

This is the grader's own reading. It does not replace the report, and it
warrants no tier.

## Points a valid report must settle

The legs raise four points that a report would have to rule on. Leg 7F, which
asserts a literal failure of (d), is the one a report must address directly.

1. **(d) does not state the range of L_0** (leg 7F).
   - The statement never quantifies L_0. delta(-1) = 0 exactly, and any orbit
     with a run of dwell < L*(j) in block j has positive mass. So the literal
     inequality fails at L_0 = -1 (and at every L_0 ≤ -1, where delta < 0 or
     = 0).
   - It holds for every L_0 ≥ 0. At L_0 = 0, delta(0) = 12 while the mass is
     at most 1/2. For L_0 ≥ 1, the proof covers it.
   - The grader's assessment: the failure occurs only where "L_0 ≤ dwell" is
     vacuous. Under the convention that L_0 is a dwell threshold, it is a
     statement-hygiene point. A report that rests **refuted-as-stated** on it
     alone would have to argue why the literal reading is the right one. The
     legs do not say which way the reviewer ruled.
2. **The author's reference-orbit pin check has no failing input** (legs 5
   and 6). On the four reference orbits, every same-block same-word class with
   two or more entries has stated modulus 2^E_min ≤ 2. So the check "same-word
   entries pinned mod 2^E_min" cannot fail there. This falls under the named
   pattern "A harness leg with no failing input is decoration". It is a
   finding about `evidence/main.py` check 6, not about the mathematics.
   Clause (c) is proved in `_proof.md`, and leg 2 and the grader's checks test
   it exhaustively.
3. **The author's reference-orbit law check is weak** (legs 5 and 6). The
   worst realized ratio R_j(L)/cap is 1/40. A cap four times smaller still
   passes, so the check cannot tell the stated cap from a false one.
4. **The author's code never tests distinct values** (leg 6). It builds a set
   of values but never checks the distinct-values hypothesis. The four
   reference orbits do satisfy it up to their first 1.

Leg 4C shows that the real region-forced map has attracting periodic orbits
with 3^n < 2^E for j = 2..6. This agrees with (f)'s "not an exact rotation
coding" and does not contradict any clause.

## Dependency reading

The grader read the live rows at 2026-11-11 01:40:33Z, after
`git fetch -q origin`, printing only these two rows:

```
| L320 | [pinch width classification](theory/wall/strips/L320_pinch_width_classification/_index.md) | wall | proved | 0 |  |
| L325 | [divclose equivalence package](theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md) | g2_divergence | proved | 1 | `Collatz.L325.claim` |
```

The frozen rows are L320 proved at tier 0, and L325 proved at tier 0. L325's
live tier (1) differs from its frozen tier (0).

The grader's own reading is that neither row is load-bearing:

- **L325** is cited as context. Clause (a) of L325 says which orbits meet the
  distinct-values hypothesis. L329 carries that hypothesis explicitly ("every
  distinct-values orbit"), and no step uses L325's content.
- **L320's GUARD sentence** is a fence about what the claim does not consume.
  Its substantive part, "do NOT cap", follows from L329's own (f). Its
  descriptive clause uses L320's terms. The corridor fact it asserts is
  established directly: every real start in B_j has an infinite in-block
  itinerary, and in-run T-values span log-width log2 3 (leg 4D).

Under this reading, (e) passes under both the frozen and the live standing.
But part (e) is the reviewer's to file, and its absence is part of the void.

## Conditions for any later acceptance

- **The frozen text is not the default-branch text.** The default branch, as
  fetched at 01:40:33Z, carries an older version of L329:
  - the statement field's clause (f) parenthetical reads "the width-1
    log2-corridor coding of rotation by log2(3) - 1";
  - `_proof.md`'s (f) paragraph is the 2026-10-31 text;
  - the frozen revision has the revised perturbed-circle-map wording, with
    the proof updated 2026-11-11T00:25:16Z;
  - `evidence/main.py` and `evidence/_index.md` are the same in both.

  An acceptance from a valid review of this subject covers the frozen
  statement. The filing must either land that text on the default branch or
  name a snapshot under `evidence/assets/` ("When the reviewed text was never
  on the default branch..."). A card whose statement field differs from the
  frozen one is a different subject.

- **The verbatim rerun line** from the evidence index must still be run from a
  repository checkout. The shim is shown to bind the same objects, but the
  line itself was not run.

## Cure

A valid report is required. The assignment is sound and can be reused as it
stands.

- **Option 1: the same reviewer files the report.** If the reviewer's isolated
  context still exists and nothing excluded has reached it, it can write
  `review/report.md` under the full contract, including an independence
  section. That report then needs a grade.
- **Option 2: a fresh review.** Otherwise a fresh reviewer runs the same
  assignment. Its legs may differ.

Either way, `review/_index.md` already lists `report.md` and must match what is
filed.

## Grader's disclosures

- **Repository reads.** All reads used `git show <rev>:<path>`, apart from
  three exceptions. The first version of `check_extraction.py` called
  `git rev-parse` on each file, and one shell line printed the default branch's
  commit id. Both were read-only. The current scripts compute blob ids from
  `git show` bytes. No file in this folder records a commit id.
- **Card reads beyond the subject.** To judge the cut, the grader listed the
  card's section labels and read the "Statement notes (fidelity)" paragraph
  and the statement field on the default branch. Also for that purpose, it diffed
  `_proof.md`, `evidence/main.py` and `evidence/_index.md` between the pinned
  revision and the default branch. The label list showed a bold token
  "refutation-failed" at the start of a line in the card body, below the
  Standing label. The grader did not read the text around it. A grade of VOID for a missing file
  does not depend on it.
- **Writes and processes.** No files were written outside this folder. No
  process was killed, and nothing in any checkout was edited, staged or
  switched.

## Files in this folder

Each Python check uses only the standard library, runs from the L329 folder as
`nice -n 10 python3 -I grade/<file>`, exits nonzero on failure, and keeps its
output beside it.

- `grade.md`: this grade.
- `check_extraction.py`, `check_extraction.out`: the extraction against the
  pinned revision.
- `check_assignment.py`, `check_assignment.out`: the verbatim contract blocks,
  the statement quotation and the cited-row list.
- `snapshot_tools.py`, `snapshot_tools.out`: rebuilds the pinned `tools`
  package in `repo_snapshot/` and checks the shim's name resolution.
- `grader_checks.py`, `grader_checks.out`: the grader's own forward-route
  checks of (b) to (e), the L_0 range and the GUARD corridor.
  `grader_checks.py` takes the asset path as an optional argument.
- `rerun/`: byte-identical copies of the reviewer's legs and asset, their
  rerun outputs, and the outputs of the author's `main.py`.
  `rerun/leg5_scratch/` holds leg 5's copies and mutants. It and
  `repo_snapshot/` are regenerable scratch.
