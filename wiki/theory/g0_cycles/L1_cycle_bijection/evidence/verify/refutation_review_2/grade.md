---
name: theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review_2/grade
title: 'L1 Cycle Bijection: Grade of the Refutation-Charge Review'
desc: |
  Grade of the L1 refutation-charge review of the subject as frozen at
  2026-11-11T00:19:14Z by a fresh-context session (Claude Opus 5.5):
  contract, assignment and independence checks, a byte check of the
  report's filing, reruns of the author evidence and both legs, an
  exhaustive abstract check of the bridge on maps of up to seven points,
  and a ruling on the parenthetical's reading; grade PASS, the tier-1
  acceptance under conditions C1-C4; D1-D8 confirmed, none load-bearing.
tags: []
sources: []
created: 2026-11-11T03:01:24Z
updated: 2026-11-11T03:01:24Z
---

# L1 Cycle Bijection: Grade of the Refutation-Charge Review

## Grade

**PASS.** The report's verdict is **refutation-failed**, and the grader
confirms it. The report meets the whole report contract, and its independence
record holds. Under `docs/verification.md` "Independence and the assignment",
this PASS grade on a whole-claim review under a refutation charge, with the
verdict refutation-failed, is itself the tier-1 acceptance of L1. That
acceptance has conditions, set out under "Acceptance and conditions" below.
The main condition is that it covers only the frozen subject. The default
branch's card currently has a different statement field.

## Grader

- **Role.** The grader. A fresh-context session (Claude Opus 5.5), distinct
  from the author of L1, from the preparer of the assignment and extraction,
  and from the reviewer. It was given only the grading task. It did not take
  part in L1's statement, proof, evidence, assignment or review.
- **Date of grading.** 2026-11-11 (UTC).
- **Not read.** Following the grading task, the grader did not open any
  earlier review or grade of L1, or the card's Standing, Status, History or
  Roadmap text.
- **Exposure, disclosed.**
  - A name-only listing of the claim folder at the reviewed revision showed
    the file names of an earlier review folder under
    `evidence/verify/refutation_review/`. No file in it was opened.
  - The grading task named an earlier grade folder in the L1 workspace. It was
    not opened.
  - To confirm the card has no Conventions or Scope paragraph, the grader
    listed the card's headings and front-matter key names. It also read the
    first 22 characters of the six lines that contain "convention" or
    "scope". None starts a Conventions or Scope paragraph. The grader also
    saw the card's `status` key at the boundary of the statement field, and
    read its `depends_on` key.
  - The grader compared the reviewed statement field and proof with the
    default branch's versions (see "Subject on the default branch").

## What was graded

- **Report.** The reviewer's report, to be filed as
  `wiki/theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review_2/report.md`,
  with its two legs, `cycle_bijection_check.py` and
  `author_harness_audit.py`, and their outputs in the same folder. It was
  graded from the review folder of the commission.
- **Subject.** The paths the report names, frozen as they stood at
  2026-11-11T00:19:14Z:
  - `wiki/theory/g0_cycles/L1_cycle_bijection/_index.md`: the `statement:` field only;
  - `wiki/theory/g0_cycles/L1_cycle_bijection/_proof.md`: the whole file;
  - `wiki/theory/g0_cycles/L1_cycle_bijection/evidence/_index.md`: the whole file less
    the `evidence/verify/` link row;
  - `wiki/theory/g0_cycles/L1_cycle_bijection/evidence/main.py`: the whole file;
  - `tools/core/harness.py`, `tools/core/maps.py` and `tools/core/dyadic.py`:
    whole files.
- **Contract.** `docs/verification.md` and `docs/anatomy.md` as they stood at
  the same time. Both are byte-identical on the default branch at grading.
- **Live ledger.** `wiki/standing.md` on the default branch, read at
  2026-11-11T02:09:13Z.

## Filing of report.md

The reviewer's file write was refused. The reviewer returned the report as
text, and the commissioner filed `report.md` from it. The grader checked the
filing byte for byte (`filing_integrity_check.py`).

- `report.md` equals the returned text from the report's title line to the
  end, plus one final newline. The title occurs once. The returned verdict
  field and the report's verdict section both read refutation-failed in full.
- The returned text has a 1137-character preamble before the title, addressed
  to the commissioner. It says the write was refused. It repeats the `.prep`
  name exposure, which the report also discloses. It also notes housekeeping:
  a `__pycache__` folder deleted from the reviewer's own folder, a hung run
  stopped and given a timeout, and the subject unchanged. None of this is
  report content the contract requires. The relevant facts already appear in
  the report: the exposure under Independence, and the 30 s timeout under
  part (d) and in the leg.

**Ruling: the filing does not affect the record's validity.** The report text
is the reviewer's own, unchanged except for the final newline. The
commissioner added no mathematical content, and the filing note discloses the
filing. The reviewer's legs and outputs are the reviewer's files, and both
legs reproduce their filed outputs exactly (below).

Two filing items for the integrator. Neither affects the grade.

- `reviewer_return.json` is the reviewer's returned message. It holds
  absolute local paths and process details. The durable record excludes
  message records and process detail, so do not file it in the claim's
  `evidence/verify/` folder. Keep it with the private run state. This grade
  records that `report.md` matched it.
- On line 6 of `filing_note.md`, the parenthetical after "The commissioner"
  names the commissioner rather than giving its role. Remove it as an
  identity edit, and list the edit on the record's index page. The quoted
  refusal message on line 4 can be shortened to "the file write was refused".

## Assignment check

The assignment meets items 1 to 7 of "Independence and the assignment".

- **Charge.** The refutation charge is stated, with all three verdicts
  spelled in full.
- **Statement and consumed rows.** The statement is quoted byte for byte. The
  derived list of consumed ledger rows is empty, and that is correct. The
  frozen statement and proof cite no other claim. The only claim id in the
  extraction is L1, and the only wikilinks are L1's own pages. The card's
  `depends_on` is empty, both at the reviewed revision and on the default
  branch.
- **Extraction.** The extraction matches the commission's pinned revision
  byte for byte. Five whole files are identical. The statement extract equals
  lines 13-32 of the card. The evidence index equals the file less lines
  19-25. The card has no Conventions or Scope paragraph to carry. At that
  revision the claim folder holds no other proof pages and no `util/` or
  `assets/` folder.
- **Contract text.** All 11 verbatim quotations in the assignment equal their
  cited line ranges of `docs/verification.md`, `docs/anatomy.md` and
  `docs/approach_vetting.md` (`assignment_quotation_check.py`). They include
  the complete report contract and audit checklist, with the Collatz-specific
  checklist item.
- **Other items.** Item 5 (durable home), item 6 (dependency reading) and
  item 7 (not applicable) are present.
- **Exclusions.** The assignment supplies no author plan, motivation,
  advocacy, sibling verdict or approach information. It does reveal that an
  earlier review exists: the filing name `refutation_review_2` and the
  manifest's note on the cut row both show this. It gives no content or
  verdict of that review. This is immaterial: nothing in the report depends
  on it, and the charge is unaffected.

## Report contract check

| Part | Met | Grader's finding |
| --- | --- | --- |
| Subject block | Yes | Gives the role and independence facts, with the model disclosed and no names. Gives the repository-relative paths, the part of each file read, and the freeze date and UTC time. Gives the claim scope and convention, where the reasoning sits, and the code locations with concrete rerun lines. Carries no commit, blob or hash. |
| Independence section | Yes | Records the separation from authorship, the material allowed and read, and that the frozen subject was unchanged, checked against the manifest. Discloses the one exposure. Records facts, not a transcript. |
| (a) Restatement | Yes | Keeps the domain Z+, the strict cycle definition, both maps, the trivial cycles, both directions of the bijection, the odd-set and length clauses, and both consequence sentences with the constant B. It renders the parenthetical in its coherent reading. |
| (b) Checklist verdicts | Yes | All 7 canonical modes, the Collatz-specific mode and all 12 named patterns each get an explicit verdict, with "not applicable" marked where it applies. The two neighboring disciplines are reported. "Verifier quotations are claims" is correctly left to the grader (see condition C4). |
| (c) Weakest steps | Yes | Three steps, re-derived in the reviewer's own words: closure of Phi(S) under T; one orbit of length p - w and p + w, with the inverses; and the consequence sentences. The grader checked each line (below). |
| (d) Strongest attack | Yes | The unique-preimage attack, explained and shown to fail. Supported by an independent census by a different route than the author's, across 13 maps of the form 3x + k. Also includes the definitional, zero, consequence-sentence and evidence-surface attacks. Defects D1-D8 come with exact witnesses. |
| (e) Dependencies | Yes | No claim is consumed. The reading is recorded with its date. The grader confirms it against the live ledger. |
| Verdict | Yes | refutation-failed, spelled in full. |
| Durable evidence | Yes | Both legs are deterministic, exit nonzero on failure, use exact integer arithmetic, and carry rerun lines. Neither depends on `subject/`, `runner/` or a local absolute path. The audit leg takes the program path as an argument. |

## Independence record and materiality ruling

**The `.prep` name exposure is immaterial.** The reviewer saw only the names
of three preparer files: `build_subject.py`, `build_assignment.py` and
`assignment_template.md`. It opened none of them. The names carry no
mathematical content about L1. No attack direction in the report follows from
them, and nothing in the report could only have come from them. No fresh
reviewer is needed.

**One observation, with no finding.** The grader's own name-only exposure
(above) showed file names in the earlier review folder that suggest mutation
themes. Those themes resemble four of the reviewer's mutants: replacing the
inserted value by its half, inserting before rather than after, inserting
after every element, and deleting every even element. These are the obvious
single-site corruptions of Phi and Psi, and a fresh session working from the
same claim would be expected to pick them. The reviewer's main attacks owe
nothing to those names. They are the parity-vector census, the 3x + k family,
the loose-definition and zero attacks, the reading of the parenthetical, and
the sweep-budget survivor. The reviewer's record states that it read nothing
in the repository. Nothing in the record supports an exposure finding.

## Reruns

All runs used nice 10, with Python 3 and the standard library.

- **Author's program.** The evidence index's line was run on the frozen
  copies, with the preparer's shim making `tools` importable. Both `--quick`
  and the default run print "ALL CHECKS PASS (23 checks)" and exit 0, in
  0.12 s and 0.48 s. The "< 1 s" runtime note holds.
- **Reviewer's `cycle_bijection_check.py`.** Run from an unrelated
  directory: exit 0, 39 checks, 7.6 s. The output is byte-identical to the
  filed `cycle_bijection_check_output.txt`
  (`rerun_cycle_bijection_check_output.txt`).
- **Reviewer's `author_harness_audit.py`.** Run on the frozen `main.py`: exit
  0, 10 checks, 31 s. The output is byte-identical to the filed
  `author_harness_audit_output.txt`
  (`rerun_author_harness_audit_output.txt`). This confirms D4, D5 and D7: 2985
  of 4000 starts were silently skipped at budget 20, the program stayed
  green, and the wrong-shortcut mutant did not terminate. Nothing under the
  extraction or the shim changed, and no stray process remained.

## Grader's own attacks

**The proof, re-derived.** The proof is correct. Its working content is this.
For odd x, C(x) = 3x + 1 is even and C(3x + 1) = T(x). For even x,
T(x) = C(x). So T is C on even points and C applied twice on odd points, and
D (or E) is the set of C-images of the odd points.

- *Phi side.* In the cyclic C-order of a C-cycle, no two odd points are
  adjacent. Deleting D removes exactly the point after each odd point. T then
  sends each survivor to the next survivor. A "next element" map on a
  nonempty cyclically ordered finite set is one cycle.
- *Psi side.* Disjointness of E and the T-cycle, and injectivity of
  u ↦ 3u + 1, both follow from injectivity of T on the cycle.
- *Inverses.* Both maps fix the odd set, so the deleted and inserted sets
  agree.

On Z+ every cycle has an odd point (x = x/2^p forces x = 0), so the nonempty
case holds. Steps (1) to (4) need nothing beyond the cycle definition and this
arithmetic. The grader found no gap. The reviewer's three re-derivations in
part (c) are accurate line by line.

**A structurally different check** (`grader_check.py`, 20 checks, all pass,
12 s). It differs from both the author's start sweep and the reviewer's
parity-vector census.

- *Exhaustive abstract check.* The bridge is checked on every map C on a set
  of n ≤ 7 points with C(odd) inside even, with T defined as above: 2,132,634
  maps at n = 7, holding 3,547,760 C-cycles. Every clause holds: Phi lands on
  T-cycles with the same odd set and size p - w, Psi lands on C-cycles of
  size p + w, both composites are the identity, and Phi is a bijection of the
  cycle sets.
  - Any counterexample to L1's bijection clauses would lie inside a finite
    C-closed set: the C-cycle itself, or the T-cycle with its inserted points.
    So this covers every possible local configuration up to seven points,
    including ones the Collatz maps cannot realize.
  - This is base-case evidence of the mechanism only. The proof carries the
    universal content.
- *Falsifiability.* Dropping "C(odd) even" breaks the bijection at once. The
  witness is one odd point that C fixes; Phi empties its cycle. Three wrong
  bridges are each caught at n ≤ 4.
- *Other multipliers.* The bridge holds on the nontrivial positive cycles of
  5x + 1, 5x + 3, 7x + 1 and 7x + 3 reached from starts in [1, 3000]. No
  completeness is claimed.

**The consequence sentences.** Both hold. The trivial pair {1, 4, 2} and
{1, 2} correspond, so Phi restricts to a bijection between the nontrivial
cycles of each map. Corresponding cycles have the same odd set, so the
B-threshold equivalence holds for every real B.

**The parenthetical: the grader's ruling on its reading.** The sentence reads
"a threshold that refers to anything other than the cycle's odd elements, such
as its length, need not transfer". The grader agrees with the reviewer that
only one reading is coherent: the correspondence does not carry such
thresholds across. That reading is true.

- Corresponding cycles differ in length by w ≥ 1. The trivial pair already
  has lengths 3 and 2.
- The other reading is factual: on Z+, some such threshold fails the "iff".
  That reading is equivalent to the existence of a nontrivial positive cycle.
  - If none exists, every threshold holds vacuously on both sides.
  - If one exists, take L as the least length of a nontrivial C-cycle. Then
    "length at least L" holds for every nontrivial C-cycle but fails for that
    cycle's T-partner.
  - So the factual reading would assert an open problem. It is not what the
    sentence means, and the record does not warrant it.

The acceptance covers the parenthetical in the coherent reading only.

**The reviewer's defects.** The grader confirms D1-D8 as stated. None is a
counterexample to the statement or a gap in steps (1) to (4).

- D1 is a literal misstatement after the QED. {1, 4, 2} is not a T-cycle,
  because T(4) = T(1) = 2.
- D2 and D3 describe the proof inaccurately. Nothing in the argument depends
  on them.
- D4 to D7 concern the evidence's docstring and robustness, and are
  reproduced above.
- D8 is the ambiguity ruled on above.

The grader adds one negligible item. The evidence index's description says
"mutation checks" in the plural, but the program has one.

## Dependencies at verdict filing

L1 consumes no claim as a premise. The grader read the live ledger,
`wiki/standing.md` on the default branch, at 2026-11-11T02:09:13Z. No row
applies, so none was read beyond the table header. The card's `depends_on` is
empty, both on the default branch and at the reviewed revision. Part (e) is
satisfied. There is no premise to promote first.

## Subject on the default branch

The reviewed text is not yet on the default branch. It sits on a non-default
branch, one commit ahead of the default branch's head at grading. On the
default branch:

- **The card's statement field differs.** Its last consequence clause reads
  "any lower bound on the number of odd elements of a nontrivial cycle
  transfers verbatim between the two conventions". The reviewed text has the
  constant-B clause and the parenthetical instead.
- **`_proof.md` differs** in the same two places: the claim summary and
  step (4).
- **The other subject files are byte-identical:** `evidence/_index.md`,
  `evidence/main.py` and the three `tools/core` modules.

## Acceptance and conditions

This PASS grade, with the verdict refutation-failed, is the tier-1 acceptance
of L1 for the frozen subject named above. The conditions are:

- **C1. Subject binding.** The acceptance covers the reviewed `statement:`
  field byte for byte, read with the parenthetical as ruled above. It does not
  cover the earlier wording now on the default branch's card. It takes effect
  when the reviewed statement field, proof and evidence land on the default
  branch unchanged, apart from the corrections listed below. Any change to
  the `statement:` field makes a new subject. That subject needs a fresh
  blind review and gets no tier from this record.
- **C2. Resolvable subject.** The record names the files as they stood at
  2026-11-11T00:19:14Z. It must resolve to the reviewed text on the default
  branch.
  - If the reviewed commit lands so that the default branch's first-parent
    history carries it at that time, nothing more is needed.
  - Otherwise, the record's index page states the UTC time at which the
    default branch first carries the reviewed text. Or it names a preserved
    snapshot of the reviewed text under `evidence/assets/`, as "Exact
    subjects and durable evidence" requires.
- **C3. Filing.** File `report.md` and the two legs with their outputs
  unchanged. Do not file `reviewer_return.json` in the claim folder. Make the
  identity edit to `filing_note.md` described above.
- **C4. Verifier quotation.** The grader did not read the card's standing
  text. Any card sentence describing this review or grade must match it:
  - the verdict refutation-failed, in full;
  - this PASS grade as the tier-1 acceptance;
  - defects D1-D8 as non-load-bearing;
  - the reading of the parenthetical;
  - the role and model attributions (reviewer and grader each a fresh-context
    Claude Opus 5.5 session).

  The integrator checks this when filing.

**Promotion order.** L1 consumes no premise, so it needs no prior promotion.
If any claim accepted together with L1 consumes it, promote L1 first and
record that order on both cards.

**Corrections this grade specifies.** These are optional. Neither is a
condition. Either may be made exactly as written, outside the statement
field, with the change disclosed on the card. The acceptance stays in force.

- D1, in Remark 1 of `_proof.md`: change "is a T-cycle of length p - w" to
  "corresponds to a T-cycle of length p - w".
- D3, in Remark 2 of `_proof.md`: replace the text from "Nothing above uses
  positivity." through "for cycles on the negative integers;" with "Nothing
  above uses positivity beyond the elements being nonzero. With 'cyclic
  permutation' read strictly (one cycle covering the set), the construction
  and steps (1)-(3) work verbatim for cycles on the negative integers;". Keep
  the rest of the remark ("the machine evidence checks ...") as it is.

Any other change to the reviewed proof or evidence, such as for D2 or D4 to
D7, is welcome. It is read under the contract's rules for later changes; this
grade does not pre-approve it. D8 could be fixed only by changing the
statement field, which C1 treats as a new subject. The grader advises against
changing the statement only for D8. Its coherent reading is true and is ruled
above.

## Files beside this grade

All are in this grade folder. Rerun each from any directory with Python 3.

- `grader_check.py`, with output `grader_check_output.txt`.
  Rerun: `python3 grader_check.py` (12 s) or `--quick` (under 1 s).
  It is self-contained and deterministic, and exits nonzero on failure.
- `rerun_cycle_bijection_check_output.txt` and
  `rerun_author_harness_audit_output.txt`: the grader's reruns of the
  reviewer's legs, byte-identical to the filed outputs.
- `filing_integrity_check.py`, with output
  `filing_integrity_check_output.txt`.
  Rerun: `python3 filing_integrity_check.py <review folder>`.
  It reads `reviewer_return.json`. If that file stays out of the tree under
  C3, this check is historical: it read the returned record as it stood on
  2026-11-11.
- `assignment_quotation_check.py`, with output
  `assignment_quotation_check_output.txt`.
  Rerun: `python3 assignment_quotation_check.py <assignment.md> docs/verification.md=<file> docs/anatomy.md=<file> docs/approach_vetting.md=<file>`,
  with the three pages as they stood at 2026-11-11T00:19:14Z. It is a
  commissioning check and is historical if the assignment is not filed.
