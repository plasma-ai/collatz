---
name: theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_3/grade
title: 'L325 Grade: Whole-Claim Refutation Review'
desc: |
  Grade of the L325 refutation-charge review of the statement as
  frozen at 2026-11-11T00:26:38Z by a fresh-context session (Claude
  Opus 5.5): filing, extraction and assignment checked by program,
  the reviewer's programs rerun, seven mutations of the reviewer's
  legs each caught, own checks K1 to K6 and a re-derivation of (a),
  (b), (c) and (e); grade PASS, verdict refutation-failed confirmed,
  the tier-1 acceptance with x_{s_0} and x_k in (e) read as T-clock
  values, the Scope paragraph's tame-face exclusion outside it, and
  three integration conditions.
tags: []
sources: []
created: 2026-11-11T02:56:00Z
updated: 2026-11-11T02:56:00Z
---

# L325 Grade: Whole-Claim Refutation Review

***

## Grade

**PASS.** The review's verdict is **refutation-failed**, and this grade
confirms it.

The report contract is met. `docs/verification.md` ("Independence and the
assignment") says that a PASS grade on a whole-claim review under a refutation
charge, with the verdict refutation-failed, is itself the tier-1 acceptance.
This grade is therefore the tier-1 acceptance of L325, with the scope and the
integration conditions below. The card records the tier and cites this grade.
It asserts no tier of its own.

**Scope of the acceptance.**

- It covers the frozen `statement:` field of L325: clauses (a), (b), (c) and
  (e), every displayed constant and inequality, and the "Contrapositive"
  sentence of (e), which is a per-orbit statement and is proved in that form.
- In clause (e), x_{s_0} and x_k are read as T-clock values. The clause's own
  frame ("on the T-clock fix a base time s_0") and the proof's window ledger fix
  this reading. Under the other reading, where x_{s_0} is the s_0-th odd point,
  the parenthetical bound "tame values ... below x_{s_0} 2^W P_inf" is not
  proved. Given the floor, it would hold only if no divergent orbit exists
  (finding F2, section 6). The acceptance does not cover that reading.
- It does not cover the tame-face exclusion in the Scope paragraph, which
  composes clause (e) with L683. That conclusion rests on L683, which is tier 0
  in the live ledger (finding F1).

**Conditions at integration.** The integrator meets these before the card
records tier 1.

1. The card's standing text says that the acceptance reads x_{s_0} and x_k in
   clause (e) as T-clock values. The `statement:` field is not edited. Any
   change to it makes a new frozen subject, which this acceptance does not
   cover.
2. The card does not present the tame-face exclusion as warranted at tier 1.
   Its standing text says that this conclusion rests on L683 and carries L683's
   live tier, which is 0 at this grade's reading. If the standing remark that
   was withheld from the reviewer at that point already says this, the
   condition is met. If L683 later stands at tier 1 or higher with no stale
   mark, the qualification may name that tier instead.
3. The integrator makes the "Verifier quotations are claims" check, which this
   grade could not make (section 2). It compares two kinds of text with the
   filed reports: the proof paragraph withheld from the reviewer, which recounts
   an earlier review, and the card's standing text. It corrects any sentence
   that misstates a ruling. This check does not touch the mathematics accepted
   here.

**Promotion order.** None is needed. The proof uses no ledger row as a premise.
L63, L92, L326 and L683 appear only as context, as frame agreement, or (L683) in
the Scope composition. None needs to be promoted before L325.

**Authorized correction (optional).** The Conventions sentence "an
unconditional cap ln P_p <= 1/2 + (1/6) ln p on divergent orbits" fails
literally at p = 0 (finding F3). The integrator may change it to "an
unconditional cap ln P_p <= 1/2 + (1/6) ln p for p >= 1 on divergent orbits".
If it does, the card must say that its current text differs there from the
reviewed text. This correction stays in reviewed bytes outside the `statement:`
field, so it leaves the acceptance in force (`docs/verification.md`, "Grading
and claim standing").

## Grader

- **Role.** The grader: a fresh-context session (Claude Opus 5.5), given only
  this grading assignment.
- **Independence.** The grader is distinct from the author, the preparer and
  the reviewer. It took no part in writing, preparing or reviewing L325.
- **Date of grading.** 2026-11-11 (UTC).

## What was graded

- **Report.** The review's `report.md`, to be filed as
  `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_3/report.md`.
  Its legs `independent_check.py` and `rerun_sealed.py` and their captured
  outputs were graded with it.
- **Subject.** The files as frozen at 2026-11-11T00:26:38Z, read through the
  preparer's extraction:
  - `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md`:
    the `id` and `statement` fields and the Scope and Conventions paragraphs;
  - `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_proof.md`;
  - `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/_index.md`
    and `evidence/main.py`;
  - `tools/` (25 modules);
  - the `id` and `statement` fields of
    `wiki/theory/wall/drift/L63_quantified_drift_floor/_index.md`,
    `wiki/theory/spine_potential/L92_renormalized_value_identity/_index.md`,
    `wiki/theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md` and
    `wiki/theory/spine_potential/L683_garcia_tal_floor/_index.md`;
  - the header and the L63, L92, L326 and L683 rows of `wiki/standing.md`.
- **Contract.** `docs/verification.md` and `docs/anatomy.md` as they stood at
  the freeze.
- **Live standing.** The L63, L92, L326 and L683 rows of `wiki/standing.md` on
  the default branch, read at 2026-11-11T01:59Z.

## Grader's read set

- **Read.**
  - The assignment and every file of the extraction.
  - The review folder: `report.md`, both programs and their outputs,
    `filing_note.md`, `reviewer_return.json` and `scratch/`.
  - `docs/verification.md` and `docs/anatomy.md` at the pinned revision, by
    `git show`.
  - The four live standing rows.
- **Not read.** Earlier reviews or grades of L325, including the earlier grade
  folder beside this one. Also not read: the card's standing text, the L325 row
  of `wiki/standing.md`, any other workspace folder, and the web.
- **Processed by program, not displayed.** `check_extraction.py` and
  `check_assignment.py` read the pinned card, proof and evidence index, and
  `docs/approach_vetting.md`, by `git show`. They print only booleans and
  character counts. From the withheld spans the grader learned only their
  lengths and shapes:
  - three parentheticals on the card, of 24, 49 and 6 characters;
  - one paragraph of 635 characters in the proof;
  - one link paragraph of 648 characters in the evidence index.
- **Other repository contact.** The grader also ran `git fetch` and two
  `git rev-parse` calls, which resolved the pinned revision and the
  default-branch head and read no file content. The repository's environment
  interpreter ran `rerun_sealed.py`. That runner takes the checkout off the
  import path and stubs `wiki.core`. Its import audit found no module from
  outside the extraction and the interpreter's library paths.
- **Exposure.** None material. The session context carried the
  organization-wide agent instruction file, which has no claim content. A
  directory listing showed the name of the earlier grade folder, which says
  that an earlier grade was void because the report was missing. Nothing in
  that folder was read. The name concerns filing, not mathematics, and this
  grade checked the filing on its own (section 1).

## 1. Filing of report.md

`check_filing.py` shows that `report.md` is byte-identical to the
`summary` field of `reviewer_return.json`, taken from its title line to the
end, plus a final newline. Both are 26,699 bytes.

- The 2,549 characters before the title are the reviewer's own summary and a
  separator line. They are not part of the report, and they agree with it.
- The return's `verdict` and `problems` fields agree with the report.
- Every file the return lists is present.

**Ruling: the filing does not affect validity.** The report is the reviewer's
text, unchanged. The commissioner acted only as a clerk, after the verdict, and
added no content. The filing note discloses this route.

**Filing set (for the integrator; not a validity matter).**

- File `report.md`, `independent_check.py` and `rerun_sealed.py`.
- The two captured outputs may travel as reference. They carry no evidentiary
  weight (`docs/anatomy.md`, "Evidence"). This grade reproduced both byte for
  byte.
- Do not file `reviewer_return.json`. It is a returned message, it names
  absolute local paths, and its report text duplicates `report.md`.
  `docs/verification.md` excludes message transcripts from the durable record.
- Do not file `scratch/` (assignment section 5).
- On the record's index page, state the route in one sentence: the commissioner
  filed the report verbatim from the reviewer's returned text, and the grade
  verified byte identity. Leave out the quoted tool refusal and the
  commissioner's role label.

## 2. The assignment against the exclusions and the contract

**Items.** The assignment carries items 1 to 6 of the list in
`docs/verification.md`. It marks item 7 as not applicable (one claim, not a
second cycle), which is correct.

**Exact subject.** `check_extraction.py` compared the extraction with the
pinned revision:

- the 26 whole files are byte-identical;
- the 8 cut files consist of verbatim fragments in source order;
- the L325 `statement:` field is whole;
- the frozen standing rows equal the pinned rows;
- `subject/` holds exactly the 35 files of the manifest, with no bytecode or
  stray file.

Each withheld span has the shape the assignment declares: three parenthetical
remarks inside the Scope and Conventions paragraphs, one paragraph with no
heading in the proof, and one link paragraph in the evidence index.

**Contract text.** `check_assignment.py` compared every quoted block with the
pinned docs.

- The report contract, the audit checklist and the anatomy "Evidence" section
  are quoted whole, heading to next heading.
- The Collatz-specific checklist paragraph is quoted whole.
- Every other block is verbatim, with one exception. The verdict-words block
  joins two paragraphs of "Grading and claim standing" that are not adjacent,
  and it does not mark the gap. The two paragraphs left out concern stale
  standing and refutation certificates. The review needed neither. Ruling:
  immaterial.

**Ledger rows.** A scan of the subject finds L63, L92, L326 and L683 in the L325
files, besides L325 itself. The other ids (L31, L393 and L526 to L529) occur
only inside the statement fields of L63 and L683. The assignment's list is
complete.

**Assignment defect, immaterial.** Section 3 says that the whole `tools`
package is supplied because its `__init__.py` imports every module. But
`tools/core/ledger.py` and `tools/core/screen.py` import `wiki.core` at load
time, and the extraction does not supply it. The reviewer found this (F5).
`wiki.core` is not a ledger row, and the L325 checks never call it. The sealed
rerun with an empty stub gives identical results, which this grade reproduced.
Ruling: immaterial.

**Exclusions.** The subject carries no private plans, advocacy or sibling
verdicts. The card's standing remarks, the proof note on an earlier review and
the evidence `verify/` row are withheld. Two items tell the reviewer only that
earlier reviews exist: the durable-home name `refutation_review_3` and the
marker text "a note that recounts an earlier review". Neither carries a verdict
or any mathematics. Content test: nothing in the report could only have come
from them, and no attack follows them. Ruling: immaterial.

**Not checked here.** The "Verifier quotations are claims" check needs the
card's standing text and the earlier reports. This grade's read set excludes
both, so the check passes to the integrator (condition 3).

## 3. The report contract, part by part

- **Subject block: complete.** It gives the reviewer's role and independence
  facts; the repository-relative paths, with the freeze date and time; the
  examination date (2026-11-11, UTC); the claim scope and convention; and the
  code locations and rerun lines.
- **Independence section: complete.** It records:
  - separation from authorship;
  - the material allowed and actually read;
  - that the subject stayed unchanged, which this grade confirmed directly;
  - two exposures, the organization-wide instruction file and the execution of
    `wiki.core` from the checkout during the prescribed rerun, with its
    contents unread.

  Rulings on both: immaterial. The file has no claim content. The execution
  revealed only where the module came from.

- **(a) Restatement: met.** It keeps every quantifier, the convention, the
  conditional form of (e) and the per-orbit form of "Contrapositive". It writes
  n_t for T-clock values and flags the notation overload.
- **(b) Checklist verdicts: met.** All seven canonical failure modes, the
  Collatz 2-adic item and all twelve named patterns have explicit verdicts. The
  two neighboring disciplines are reported where they apply.
- **(c) Weakest steps: met.** Three steps are re-derived in the reviewer's own
  words: the ledger to finiteness, the (1) <=> (2) constants, and the
  pigeonhole with the dyadic bracket.
- **(d) Strongest attack: met.** The notation attack on (e) is given with an
  exact witness and the reason it fails as a refutation. The other attacks are
  listed.
- **(e) Dependencies: met.** It gives the reading with its UTC time and the
  rows as read, a premise analysis, a treatment of each cited row, and a
  prospective reading.
- **Form.** The verdict words are written in full. The report contains no
  commit or blob id and names no person, agent, session or harness.

## 4. Reruns of the reviewer's code

`rerun_reviewer.py` reran both programs and compared their output with the
filed output.

- `independent_check.py`: 28 of 28 checks pass, exit 0, output identical to
  the filed output. It took 2.6 s under Python 3.13 and 4.2 s under 3.9.
- `rerun_sealed.py` in `--quick` and full modes: 8 of 8 checks pass in each,
  exit 0. `tools` came from the extraction, and no module came from outside.
  The output is identical to the filed output.

The rerun line of the frozen evidence index runs `main.py` from a repository
root. Run verbatim, it would execute the live checkout instead of the frozen
bytes. The sealed runner executes the frozen bytes with the same interpreter.
The substitution matters only for `wiki.core`, and the stub shows the result
does not depend on it. The evidence index's "both modes cover every check" is
true: `--quick` changes only the range of the (b) sweep.

## 5. The grader's own attacks and checks

All in `grade_legs.py`, 25 of 25 passing, exit 0.

**M. The reviewer's legs can fail.** Each of seven mutations breaks one relation
that one leg tests. Each mutated program exits 1 with that leg, and only that
leg, marked FAIL:

- A2: the two residues swapped;
- B1: 3^p replaced by 3^(p+1) in (I1);
- C1: the lower constant raised from 3 to 31/10;
- C2: the upper constant lowered from 18/5 to 17/5;
- D1: the upper dyadic weight halved;
- E1: P_win inverted in the ledger;
- F1: the odd-point bound replaced by the T-clock bound.

No leg the verdict uses is decoration.

**K1. The (1) <=> (2) constants, by a different route.** The bracket is
termwise in t = 1/(3x), with t in (0, 1/3].

- The upper constant follows from 2t/(2+t) <= ln(1+t) and
  2t/(2+t) >= (5/6)t, which holds exactly when t <= 2/5.
- The lower constant follows from ln(1+t) <= t(2+t)/(2(1+t)) <= t.
- Both rational inequalities hold exactly. The rational bounds bracket the
  60-digit logarithm at every sampled x up to 10^6.

This route does not use the statement's t - t^2/2 bound, and it agrees with it.

**K2. The extremal ratio in the claim's own units.** S_p/ln P_p is at most the
largest termwise ratio 3t/ln(1+t), and that ratio increases with t.

- Over all positive odd inputs, the supremum is 1/ln(4/3). It lies in
  [24/7, 7/2], so 17/5 < supremum < 18/5, certified exactly.
- The supremum is attained at every all-ones prefix (1, ..., 1), not only at
  p = 1, because S_p = p and P_p = (4/3)^p exactly.
- In the class of (c), no odd point equals 1, since the odd point 1 maps to 1.
  So t <= 1/9, and the ratio is at most 3 + 3t/2 <= 19/6 < 18/5.
- The infimum 3 is approached but never attained: ratio - 3 = 5.0e-7 at
  x = 10^6 + 1.

So 18/5 is valid and not sharp. The statement claims no sharpness.

**K3. The reading of x_{s_0} in (e).** Start at 2^m · 27, with s_0 = 0 and
k = 1, so O = 0 and N = 1. Let P_pre = 1.198849 be the product over the odd
points of 27 before 1. P_pre stands in for P_inf, so this is a finite analogue
and not a counterexample.

- The T-clock bound holds for every m <= 40.
- The odd-point bound fails from m = 2 at W = 0, and from m = 5 at W = 3.

On a divergent orbit with finite P_inf, the same prepended halvings defeat the
odd-point reading. No such orbit can be exhibited.

**K4. The window ledger, by affine composition.** The ledger is
2^N n_k = 3^O n_{s_0} + c, with c updated by c -> 3c + 2^N at each odd step.
On 283,385 windows (every start up to 300, plus three large seeds):

- the ledger holds exactly;
- P_win = (3^O n_{s_0} + c)/(3^O n_{s_0}) exactly;
- P_win never exceeds the orbit's whole product;
- "W-tame <=> n_k <= n_{s_0} 2^W P_win" holds for W in {-2, -1, 0, 1, 3,
  1/2, 3/2}, over 1,381,610 tame and 602,085 non-tame cases.

**K5. The mod-3 lemma (b).** A Syracuse step built on the lowest set bit was
run over every start n <= 10^5, even starts included: 3,564,892 odd points.
Every x_j with j >= 1 satisfies x_j == (-1)^{v_{j-1}} (mod 3), and none is
divisible by 3.

**K6. The context caps in Conventions and Remarks.**

- The i-th odd non-multiple of 3 is at least 3i - 2. This was checked up to
  i = 10^5, and it holds in general: the value is 6m + 1 = 3i - 2 at
  i = 2m + 1, and 6m - 1 = 3i - 1 at i = 2m.
- The sum comparison sum_{i=2..q} 1/(3i-2) <= (1/3) ln(3q-2) holds at the
  sampled q.
- 1/3 + (ln 2)/6 < 1/2.
- The rate 1/9 equals (2/3)(1/6).

These are the steps of the report's re-proofs of the L63 and L326 forms, which
the Conventions and Remarks sentences quote.

**The grader's re-derivation.** The grader re-derived each clause
independently.

- **(a)** Suppose an orbit is unbounded but its values do not tend to infinity.
  Then infinitely many values lie in a finite set, so a value repeats. By
  determinism the orbit is then eventually periodic, hence bounded, which is a
  contradiction. Every T-orbit has infinitely many odd times, and the values
  between consecutive odd points are at most (3x_j + 1)/2. So the argument
  holds for odd points and for T-values alike.
- **(b)** Mod 3, x_j 2^{v_{j-1}} = 3x_{j-1} + 1 == 1, and 2 == -1.
- **(c)** (I1) telescopes, and (I2) follows from
  y_{p+1} - y_p = 1/(3R_p). The constants come from K1. The dyadic bracket
  groups nonnegative terms by block. The left side is strict when the sum is
  finite, as a convergent sum of positive differences. Distinctness keeps
  each V_j finite. The statement claims nothing outside the class.
- **(e)** The ledger gives n_k <= n_{s_0} 2^W P_win <= n_{s_0} 2^W P_inf at
  tame times. The second inequality is strict on a divergent orbit, because
  later odd points exist. The floor on the one orbit gives P_inf finite by (c).
  By (a) the tame values are distinct, so they are finitely many. Only that
  orbit's floor is used, which is why the per-orbit "Contrapositive" holds.

No counterexample, invalid step, unproved load-bearing step or canonical
failure mode was found in the frozen statement or its proof.

## 6. The reviewer's findings, as graded

- **F1 (Scope composition): confirmed.** The composition with L683 is valid as
  an implication: the map, the objects and the quantifier match L683's
  statement. As an outright conclusion it rests on a tier-0 row. Handled by
  the scope of the acceptance and condition 2.
- **F2 (notation in (e)): confirmed, with one correction of emphasis.** The
  report's summary says the odd-point reading "falsifies the parenthetical
  bound" with the witness n_0 = 12.
  - That witness defeats only the window form with P_win, which is the
    proof's intermediate. The statement's P_inf display holds there
    trivially, because the orbit of 12 enters the cycle at 1 and so its P_inf
    is infinite.
  - Under the odd-point reading, the display fails exactly on a divergent
    orbit with a finite reciprocal sum (K3 shows the mechanism). No such
    orbit can be exhibited, so that reading leaves the parenthetical unproved,
    not refuted. The report's part (d) says this correctly.

  Handled by the scope of the acceptance and condition 1.

- **F3 (p = 0 in Conventions): confirmed.** At p = 0, ln P_0 = 0, while the
  right side is undefined or minus infinity. Handled by the authorized
  correction.
- **F4 (wording): confirmed; no mathematical effect.** "Contrapositive" and
  "exact two-sided constants" are inside the `statement:` field, so they stay
  as frozen. "Filed form is sharper" mixes two clocks: on the odd-point clock
  the two forms are equal. "Harmonic tail" would read more precisely as
  log log p growth.
- **F5 (evidence and reproducibility): confirmed.**
  - Author leg 4 checks a polynomial identity on a grid and never evaluates
    the displayed bracket on an orbit. Reviewer legs C1 and C2 and grader leg
    K1 cover that gap.
  - The tame sub-check of leg 6 follows algebraically from its ledger
    sub-check.
  - The `wiki.core` import is immaterial (section 2).
- **Grader's note on the report.** The report says the supremum 1/ln(4/3) is
  "attained only at the one-term prefix (1)". It is attained at every all-ones
  prefix (K2). The conclusion, that 18/5 is valid and not attained in the
  claim's class, stands. No effect on the verdict.

## 7. Dependencies at grading

These rows were read from the default branch at 2026-11-11T01:59Z:

```text
| L63 | [quantified drift floor](theory/wall/drift/L63_quantified_drift_floor/_index.md) | wall | proved | 1 |  |
| L92 | [renormalized value identity](theory/spine_potential/L92_renormalized_value_identity/_index.md) | spine_potential | proved | 0 | `Collatz.L92.claim` |
| L326 | [mod3 sieved packing cap](theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md) | g2_divergence | proved | 0 | `Collatz.L326.claim` |
| L683 | [garcia tal floor](theory/spine_potential/L683_garcia_tal_floor/_index.md) | spine_potential | proved | 0 | `Collatz.L683.claim` |
```

They are identical to the frozen rows and to the reviewer's reading at
2026-11-11T01:24Z. No row is stale, and no grade is pending.

- **Premises of the proof: none.** Clause (e) assumes the floor as an explicit
  hypothesis, and the statement shows this. The implication is warranted. The
  antecedent stays unresolved.
- **L63 (tier 1): context only.** The report re-derives the cap for p >= 1, and
  K6 checks its steps.
- **L92 (tier 0): frame agreement only.** (I1) and (I2) are re-derived in the
  proof and checked by legs B1, B2 and K4.
- **L326 (tier 0): context only.** It is used in Conventions and in the proof's
  Remarks. The report re-derives the sieved cap from (b) and distinctness, and
  K6 checks its packing steps.
- **L683 (tier 0): the Scope composition only.** Condition 2 handles it.

Part (e) is met under the live reading. Nothing in this acceptance depends on a
pending standing.

## 8. Files and rerun lines

The grade folder holds these files. Run each at nice 10.

- `check_filing.py` (output `check_filing.output.txt`):
  `python3 -I -B check_filing.py <review_folder>`.
- `check_extraction.py` (output `check_extraction.output.txt`):
  `python3 -I -B check_extraction.py <clone> <pinned_revision> <subject_root>`.
- `check_assignment.py` (output `check_assignment.output.txt`):
  `python3 -I -B check_assignment.py <clone> <pinned_revision> <assignment.md> <subject_root>`.
- `rerun_reviewer.py` (output `rerun_reviewer.output.txt`):
  `python3 -I -B rerun_reviewer.py <review_folder> <subject_root> <python> <python_with_typer_and_yaml>`.
- `grade_legs.py` (output `grade_legs.output.txt`):
  `python3 -I -B grade_legs.py <review_folder>/independent_check.py`. It uses
  the standard library only and runs in about 35 s.

The revision is an argument, so no commit id is written into these files. Each
program is deterministic, uses exact arithmetic in every verdict path, and
exits nonzero on failure. `scratch/` holds superseded first-run captures and is
not part of this grade.
