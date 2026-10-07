---
name: theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/grade_2
title: 'Grade 2: L9 (bad set structure) refutation-charge review of the repaired statement'
desc: |
  Second grade of the L9 refutation-charge review of the statement frozen on
  2026-10-07, by a separately spawned fresh-context grader (Claude Opus 5.5).
  Checked the assignment, the filed report against every contract part, the
  verbatim filing against the returned text and the first grade's conditions;
  reran the evidence and the reviewer's legs and re-derived (0)-(d) and the
  Barina floor. Grade PASS; tier 1 asserted.
tags: []
sources: []
created: 2026-10-07T20:34:18Z
updated: 2026-10-07T20:34:18Z
---

# Grade 2: L9 (bad set structure) refutation-charge review of the repaired statement

***

Grader: separately spawned fresh-context session, Claude Opus 5.5, distinct
from the claim's author, from the reviewer and from the first grader of this
cycle, given only the grading assignment.

**Grade: PASS.** Tier asserted: **1**, for the L9 statement as frozen on
2026-10-07. The reviewer's verdict is **refutation-failed**. The report meets
every part of the contract in `docs/verification.md` "Report contract — void if
any part is missing". It was written inside the blind cycle and filed verbatim
afterwards, and I rule below that this filing meets the contract. Part (b) and
the clauses of (c) and (d) that mention V hold relative to the statement's
labeled literature input, the Barina 2020 floor. The tier warrants that
implication and does not certify the reported computation.

## Report graded and filing facts

- Report graded:
  `wiki/theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/report.md`,
  self-dated `created: 2026-10-07T19:57:53Z`, verdict refutation-failed.
- Reviewer's independent code, filed with the report:
  `.../refutation_review_2/check.py` and `.../refutation_review_2/mutants.py`
  (both dated 2026-10-07T19:56Z in the folder).
- Filing facts as supplied by the commissioner. The tool harness blocked the
  reviewer from writing report files, so the reviewer returned the report's
  full text. The commissioner filed that text as `report.md` on
  2026-10-07T20:31Z. This came after the first grader graded the cycle VOID
  because the report was missing (`.../refutation_review_2/grade.md`, created
  2026-10-07T20:12:02Z).
- Verbatim check. I compared `report.md` byte for byte with the returned text
  kept outside the repository. They differ in two places only:
  1. The returned text opens with a three-line note that is not part of the
     report. It names the intended path, says the harness blocked the write,
     and gives the report's timestamp, 2026-10-07T19:57:53Z. The filing
     dropped this note.
  2. The filed file ends with a trailing newline.

  Every line from the front matter to the verdict is identical. So the filed
  report is the reviewer's text.

### Ruling on a report written in the blind cycle and filed afterwards

The filing meets the contract. My reasons:

1. **What the contract governs.** The contract and "Exact subjects and durable
   evidence" govern what a report contains and where it is filed. They do not
   require the reviewer to perform the file write. The durable record holds
   the reviewer's reasoning, verdict, dependency check and independence facts,
   and it holds them unchanged.
2. **When the text was written.** The report was written before the first
   grade existed. Its timestamp of 19:57:53Z is a claim by the reviewer, but
   the record corroborates it:
   - The report describes `check.py` and `mutants.py` exactly: five legs,
     104 large seeds, 2002 and 2565 bad starts, and four mutants. The first
     grader saw both scripts in the folder at 19:56Z, before its watch began
     at 20:00Z.
   - Leg 1 of `check.py` already tests both readings of "dips", so finding F2
     comes from the reviewer's own script and not from the first grade's
     (0)(iii) remark.
   - Nothing in the report refers to the first grade or could only have come
     from it.
3. **The first grade's conditions.**
   - Condition 1 requires that a report written after that grade say when it
     was written and not be presented as the report graded there. This report
     was not written after that grade. It does say when it was written. It is
     graded here, not presented as graded there.
   - Condition 1 also says a tier from this cycle needs a filed report that
     meets the whole contract and a fresh grade of it. This grade is that fresh
     grade.
   - Condition 2 is the alternative route, and it is not needed.
   - Condition 3 still holds and is carried into the filing conditions below.
4. **Dropping the note was proper.** The dropped note is an address note with
   a harness quotation, not report content. Removing it agrees with the rule
   that lets filed records drop the names of tool harnesses. The report's
   timestamp survives in its front matter.
5. **The two grades do not conflict.** The first grade's VOID correctly
   recorded that no report existed at 20:12Z, and it stands as filed. This
   grade judges the report filed at 20:31Z. It is the judgment that authorizes
   L9's standing for the statement frozen on 2026-10-07.

One fact I rely on and cannot check independently: that the returned text came
from the reviewer and not from the commissioner. The corroboration in reason 2
makes this credible, and I accept it.

## Subject

- Frozen on 2026-10-07:
  - the `statement:` field of
    `wiki/theory/g2_divergence/b1/L9_bad_set_structure/_index.md`;
  - `wiki/theory/g2_divergence/b1/L9_bad_set_structure/_proof.md`;
  - the evidence program
    `wiki/theory/g2_divergence/b1/L9_bad_set_structure/evidence/main.py`;
  - premises: none;
  - the library source `library/barina_2020_convergence_verification/_index.md`
    with its held PDF.
- The commissioner's extraction was `tmp/review_L9/subject.md`. It is
  scratch, not a citation.
- I compared the extraction's statement block with the card's `statement:`
  field, and its proof block with the body of `_proof.md`. Both are equal up
  to whitespace. On 2026-10-07 the card file last changed at 19:42Z, and
  `_proof.md` and `main.py` at 19:38Z. All three are earlier than the
  extraction (19:51Z), so the reviewer read the frozen text.
- This is a new frozen subject. The card's Standing paragraph records that the
  statement's floor attribution was corrected on 2026-10-07. Under "Grading
  and claim standing", that correction means the 2026-09-18 record under
  `evidence/verify/refutation_review/` warrants no tier for this statement.
  So item 7 of the assignment correctly calls this a fresh blind cycle on a
  repaired statement. It is not a second cycle that needs disjoint attacks,
  and no prior attacks were due to the reviewer.
- Paths I read:
  - `docs/verification.md` (whole) and `docs/anatomy.md` section "Tiers";
  - `tmp/review_L9/subject.md` (whole);
  - the L9 card's front matter (`depends_on: []`, the `statement:` field) and
    its Standing and Roadmap sections, to check what the card says about
    reviews;
  - `evidence/main.py`, `check.py`, `mutants.py`, `report.md`, `grade.md` and
    the two record index pages `evidence/verify/_index.md` and
    `refutation_review_2/_index.md`;
  - `library/barina_2020_convergence_verification/_index.md`;
  - the held PDF, all eight pages, as extracted text.

  I did not read the 2026-09-18 report or grade, only their folder listing and
  index summaries.

## Checks

### Assignment against the exclusions

The assignment meets "Independence and the assignment", items 1 to 7:

1. It carries a refutation charge.
2. It gives the whole statement with its in-statement convention, and the
   premise list "none". The list is correct: no `L<n>` appears in the frozen
   statement or proof, `depends_on` is empty, and Remark 1 names Terras 1976
   and Everett 1977 only as context.
3. It gives the frozen cut with its date. It excludes the card's Standing,
   Status, History, Roadmap and tier, the evidence index, and earlier reviews.
4. It requires the whole of `docs/verification.md`.
5. It names the durable home.
6. It gives the rule for reading dependency standing.
7. It identifies the cycle as a fresh blind cycle on a repaired statement.

No author advocacy, plans or sibling verdicts were supplied. There is no
assignment defect.

### Report contract

| Part | Present | Notes |
| --- | --- | --- |
| Subject block | yes | role and model; frozen paths and date 2026-10-07; scope (0)-(d) and convention; code paths and rerun lines |
| Independence section | yes | separation, material read and not read, subject unchanged, exposure |
| (a) Restatement | yes | keeps the quantifiers, separates floor-dependent clauses from unconditional ones |
| (b) Checklist verdicts | yes | all 7 canonical modes, all 12 named patterns, the Collatz 2-adic item, the two neighboring disciplines |
| (c) Weakest steps | yes | three: the floor chain, the predecessor-tree converse, the dip bridge |
| (d) Strongest attack | yes | five-point attack on the floor, then eight further attacks |
| (e) Dependencies | yes | none consumed, re-derived from the frozen bytes; reading at filing stated |
| Verdict spelled in full | yes | refutation-failed |

### Independence record and exposure ruling

The report names the reviewer by role and model only. Its exposures are:

- A directory listing showed the names `evidence/_index.md`,
  `evidence/verify/_index.md` and `evidence/verify/refutation_review/`, but
  not their contents.
- The library card names L9 among the floor's consumers. That card is part of
  the subject.
- The reviewer read the helper modules `tools/core/maps.py` and
  `tools/core/orbits.py`. These are code the evidence program executes, not
  excluded material.
- The repository's standing instruction files were in context as session
  setup.

**Materiality ruling: immaterial.** By the content test, nothing in the report
could only have come from these exposures. The direction of the strongest
attack follows the subject's own floor clause and the library card. The
refutation charge was pursued in full: thirteen attacks and six findings. A
folder name says nothing about an earlier verdict or its attacks.

### Reruns

From the worktree root on 2026-10-07, with bytecode writing disabled so that
the record folder gained no cache:

- `.venv/bin/python wiki/theory/g2_divergence/b1/L9_bad_set_structure/evidence/main.py`:
  ALL CHECKS PASS (10 checks), exit 0, 1.3 s, with 2004 prefix seeds and 13498
  cousin bad elements. `--quick`: 10 of 10 pass, exit 0, 0.24 s. These match
  the report's reproducibility item.
- `python3 .../refutation_review_2/check.py`: ALL LEGS PASS, eight result
  lines across five legs, exit 0, 1.7 s. On 3n-1, 2684 prefixes avoid 1, so
  (ii) is tested non-vacuously. The bad counts are 2002 on 3n-1 and 2565 on
  3n+5, as the report states.
- `python3 .../refutation_review_2/mutants.py`: four of four mutants caught,
  exit 0.

### Source fidelity of the report's floor chain

I checked the held PDF:

- Section 5, printed pages 6-7, says the project verified "this conjecture for
  all numbers below 2^68".
- Sections 1 and 3 define the conjecture as convergence to the cycle through 1
  under C.
- Section 2 defines the first group of checks, which Barina's program belongs
  to, as descent below the start.
- Section 4 (p. 5) says the sieve leaves out numbers that "converge or join the
  path of a lower number in k steps".
- Algorithm 1 (p. 4) is transcribed exactly by `barina_algorithm_1` in
  `check.py`.

The report's findings F4 and step (c)1 cite this text accurately.

## Re-derivations

These are my own checks of the frozen text.

- **(0) Map bridge.**
  - (i) For odd n, C(n) = 3n + 1 is even and C(C(n)) = (3n + 1)/2 = T(n). So
    the C-orbit is the T-orbit with 3m + 1 inserted after each odd value m.
  - (ii) Inserted values are even and 1 is odd, so the C-orbit contains 1
    exactly when the T-orbit does.
  - (iii), reading "dips" with index k >= 0. Each inserted value 3m + 1
    exceeds the T-value m before it, so a C-value <= x gives a T-value <= x.
    The converse holds by (i).
  - (iii), reading "dips" with index k >= 1. A T-position at C-index j >= 1
    has T-index >= 1. If the inserted value 3m + 1 is <= x, the next T-value
    (3m + 1)/2 is smaller and has T-index >= 1. So both readings hold. The
    proof writes out only the first (finding F2).
  - Syracuse. From odd n, the T-orbit takes one odd step and then halves until
    it reaches an odd value, which is Syr(n). So the Syr-orbit is the odd
    T-values in order, and B on odd n is the same set when built from Syr.
- **(a) Forward closure.** The orbit of C^k(n) is a tail of the orbit of n.
  For n > 1, the orbit of n is n followed by the orbit of C(n), and n is not 1.
- **(b) Floor.**
  - Barina's Algorithm 1 iterates T. For odd n with n + 1 = 2^a q, q odd, one
    loop pass makes a odd T-steps through n + 1 -> 3(n + 1)/2 and then
    b halvings. So each checkpoint is T^s(n0), with s the running sum of
    a + b. For even n0 the first pass has a = 0 and only halves.
  - So a terminating run gives some k >= 1 with T^k(n0) < n0. A sieve join
    gives T^k(n) = T^k(n') for some n' < n.
  - Strong induction on 2 <= n < 2^68 then gives that n reaches 1 under T,
    with n = 1 as the trivial base case. By (0)(ii) it also reaches 1 under C.
    The endpoint 2^68 reaches 1 by 68 halvings.
  - If B had an orbit value <= V, that value would reach 1, and so would n.
    The floor enters only as base-case coverage.
- **(c) Decomposition.**
  - A repeated value makes the orbit eventually periodic, so the two cases are
    exclusive and exhaustive.
  - A cycle through 1 is {1, 4, 2}, so a cycle in a B-orbit avoids 1. Its
    values lie in B by (a) and above V by (b).
  - If the values are pairwise distinct, each of 1..M is visited at most once,
    so C^k(n) -> infinity. An eventually periodic orbit is bounded, so
    "distinct" and "unbounded" coincide.
- **(d) Orbit minimum and S_V.**
  - The minimum exists because every nonempty set of positive integers has
    one.
  - Each C^k(m) and, by (0)(i), each T^k(m) is an orbit value of n, so each is
    >= m. Hence sigma_C(m) = sigma_T(m) = infinity. Also m is in B by (a) and
    m > V by (b).
  - S_V lies in B. Take m > V >= 2 outside B. Its T-orbit reaches 1 at some
    index k >= 1, and 1 < m, so sigma_T(m) is finite, a contradiction. This
    step needs only m >= 2. The direction "B nonempty implies S_V nonempty"
    uses (b).
  - Predecessor trees. If C^j(n) = m with m in S_V and n visits 1 before step
    j, then m lies in {1, 2, 4}, below V. The guard m > V is needed:
    sigma_T(1) = infinity and 1 is not in B (`check.py` leg 5).
- **Consequence sentences.** "min B > V" is true read as "every element of B
  exceeds V", which "in particular" signals (finding F6). "Equivalently,
  unbounded" holds on every orbit. "B nonempty iff S_V nonempty" holds.
- **Reviewer's findings.** F1 to F6 are accurate, and none is load-bearing. I
  confirmed the details I could check:
  - F5: `min(expected) == min(t_values)` in `prefix_dip_bridge` follows from
    how `expected` is built. The 3n+1 half of the closure leg is all true in
    its range.
  - F1: on 3n-1, 5 -> 14 -> 7 -> 20 -> 10 -> 5 avoids 1, so the clauses that
    mention V do not transfer to cousins.

I found no defect, refutation or unproved load-bearing step that the report
missed.

## Grade

**PASS.** Every part of the report contract is present and sound. The
independence record is complete, and its exposures are immaterial by the ruling
above. The assignment has no defect. The verbatim filing of a report written in
the blind cycle meets the contract. The verdict, **refutation-failed**, is
supported by the report's attacks and by my reruns and re-derivations. The
dependency reading at grading on 2026-10-07: no consumed premise, so (e) is met
vacuously.

**Tier assertion.** I assert **tier 1** for L9, for the `statement:` field as
frozen on 2026-10-07, under `docs/anatomy.md` "Tiers". Part (b), and through it
the clauses of (c) and (d) that mention V and the direction "B nonempty implies
S_V nonempty", hold relative to the statement's labeled literature input: every
n <= 2^68 reaches 1 under C, from Barina 2020 (pp. 6-7) and the two bridging
steps. The tier warrants that implication. It does not certify Barina's
computation, which no repository record re-runs. Parts (0) and (a), and the
rest of (c) and (d), are unconditional.

## Filing conditions

1. **Record index.** The record's index page,
   `refutation_review_2/_index.md`, states the filing facts:
   - the reviewer returned the report as text, self-dated
     2026-10-07T19:57:53Z, because the harness blocked report writes;
   - the commissioner filed it verbatim at 2026-10-07T20:31Z, dropping only
     the reviewer's three-line address note and adding a trailing newline;
   - `grade.md` graded the cycle VOID at 20:12Z because the report was then
     missing, and it stays as filed;
   - this grade (`grade_2.md`) is the judgment that authorizes the standing;
   - the exposure ruling above.

   The index page also fills the `...` summaries left for `check.py`,
   `mutants.py` and the folder itself.
2. **Card.** The integrator reconciles the card in the same change:
   - Standing cites this grade as the tier-1 acceptance of the statement
     frozen on 2026-10-07, with the reviewer and both graders named by role
     and model.
   - Standing keeps (b) and the clauses that mention V visibly conditional on
     the literature floor.
   - Standing stops presenting the 2026-09-18 record as warranting the current
     statement. It warrants the earlier statement only.
   - The Roadmap and `evidence/verify/_index.md` are updated to match.
   - The card asserts no tier of its own. As the first grade's condition 3
     requires, it does not cite `grade.md` as acceptance.
3. **Findings.** F1 to F6 are optional and none is required.
   - F1 can be fixed in the proof's Remarks 2 and 3, outside the `statement:`
     field. Narrow Remark 3 to the content that does not mention V, and drop
     "machine-checked". Say that the floor enters directly only in (b).
   - F5 can be fixed in `evidence/main.py`, also outside the `statement:`
     field. Label the minima conjunct as implied by the interleaving, and the
     3n+1 closure half as a sample.
   - Either correction, made as described and disclosed on the card, leaves
     this acceptance in force.
   - F2, F3, F4 and F6 sit in the `statement:` field. Editing them makes a new
     frozen subject, which this record does not cover.
4. **Running the scripts.** Run `check.py` and `mutants.py` with bytecode
   writing disabled, for example with `PYTHONDONTWRITEBYTECODE=1`, or remove
   any `__pycache__/` afterwards. `mutants.py` imports `check.py` and would
   otherwise write a cache folder into the record.
