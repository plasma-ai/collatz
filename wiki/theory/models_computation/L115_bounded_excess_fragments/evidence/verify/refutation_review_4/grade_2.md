---
name: theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_4/grade_2
title: L115 — second grade of the cycle-4 refutation-charge review
desc: |
  Second grade of the fourth L115 review by a separately spawned
  fresh-context grader (Claude Opus 5.5): late verbatim filing accepted,
  contract and independence met, reviewer legs and evidence rerun, steps
  re-derived exactly. Grade PASS on the contract; the report's own exact
  witness refutes the m = 5, E = 32 clause of part (ii), so the verdict as
  graded is refuted-as-stated on that clause, not refutation-failed. No
  tier asserted.
tags: []
sources: []
created: 2026-10-07T20:38:34Z
updated: 2026-10-07T20:38:34Z
---

# L115 — second grade of the cycle-4 refutation-charge review

***

Grader: separately spawned fresh-context session, Claude Opus 5.5. Distinct
from the author, from the reviewer and from the first grader of this cycle;
spawned with only this grading assignment. Read `docs/verification.md` whole
and `docs/anatomy.md` "Tiers"; the frozen extraction; the evidence program;
the filed report, the reviewer's returned text and the reviewer's three legs;
the first grade and `grader_check.py`; and, as grader and not blind, the card's
`statement:` field, `_proof.md`, the card's Standing paragraph and the cycle-3
report's reading of the m = 5, E = 32 clause, to compare and to trace the
failure mode. Nothing outside this folder was edited.

- **Report graded:**
  `wiki/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_4/report.md`
  (reviewer: fresh-context session, Opus 5.5; reviewer's verdict
  **refutation-failed**, with five findings F1–F5).
- **Filing facts.** The reviewer's harness blocked the report write, so the
  reviewer returned the report's text. The commissioner filed that text at
  the path above on 2026-10-07 at 20:31 UTC, after the first grade
  (`grade.md` in this folder, VOID for the then-absent report). The returned
  text is kept outside the tree for comparison. I compared the two files
  byte by byte. The filed report equals the returned text, except for two
  things. First, the returned text opens with two lines from the harness
  ("NOT WRITTEN. The harness blocked writing the report file ...") naming
  the intended path; these are not report content. Second, the filed copy
  ends with a newline. Nothing else differs.
- **Subject:** the `statement:` field of
  `wiki/theory/models_computation/L115_bounded_excess_fragments/_index.md`
  with its in-statement convention, and
  `wiki/theory/models_computation/L115_bounded_excess_fragments/_proof.md`,
  frozen 2026-10-07. Also the evidence program
  `wiki/theory/models_computation/L115_bounded_excess_fragments/evidence/main.py`
  and `evidence/util/fragments.py`, and the statement fields and standing
  rows of L47, L497 and L498. The commissioner's extraction is
  `tmp/review_L115/subject.md` (ignored scratch). No library sources.

## Grade

**PASS on the report contract.** Every part is present and independent:
the subject block, the independence section, (a) through (e), and runnable
legs. The late verbatim filing meets the contract (section 2).

**The verdict as graded is refuted-as-stated, scoped to one clause. The
reviewer's refutation-failed is not accepted.** The frozen statement field
says, in part (ii): "the E = 32 upper is vacuous: L = 256 is too short to
separate from 2". The report's own leg V gives an exact witness that the
second half of this clause is false in the claim's own units. At m = 5,
L = 256, E = 32 we have maxcol_32 · 1000^256 < 1999^256. Part (ii)'s own
upper theorem then gives S_32(k) <= (2000/1999)^256 (1999/1000)^k for every
k >= 1. That bound is a window certificate at L = 256 with rate strictly
below 2. So L = 256 does separate the E = 32 fragment from 2. Only the
threshold ladder's next rung, 511/256, fails to.

The audit checklist decides this. Its named pattern "Extremal claims are
audited in the claim's own units" says that an attained/not-attained
sentence is checked by computing the extremum in the claim's own
coordinates, "never by re-verifying neighboring absolute quantities". The
ladder rung is such a neighboring quantity. The pattern "Consequence
sentences are claim surfaces" makes each such sentence refutable on its own.
The checklist calls every failure "demotion on sight, wherever found". The
report's reading "true only at the ladder's resolution" puts back the very
neighboring-quantity check the pattern rules out. The sentence names the
window length as the limit, not the ladder, and nothing in the statement
field defines "separate" as separation at ladder resolution. So refutation
did not fail on the whole frozen statement.

The defect is confined to that explanatory clause. Every theorem in parts
(i)–(v) survives, as does every recorded certificate, the certified set
{2, 4, 5, 6}, the crossing E0 = 12, J1 = 18409, the share bound and both
witnesses. No other clause and no proof step uses the false sentence. This
is a disproof of one sentence of the frozen statement. It is not a defect in
the proof of any theorem.

## Tier

**No tier is asserted.** This grade is not the tier-1 acceptance that
`docs/verification.md` "Independence and the assignment" describes. That
acceptance is a PASS on a verdict of refutation-failed, and the verdict
graded here is refuted-as-stated. The record warrants no tier for L115 as
frozen on 2026-10-07.

## 1. Assignment check

I agree with the first grade. The assignment meets items 1–7 of
"Independence and the assignment": a refutation charge; the claim and its
convention; the consumed rows L47, L497, L498; the exact subject by path
and freeze date, with the extraction's path; the full contract by reference
to `docs/verification.md` whole; the durable home; the instruction on
dependency standing; and a single claim in a fresh blind cycle, so item 7's
prior-cycle material is rightly absent. It excludes the card's Standing,
Status, History and Roadmap, its tier, the evidence index and every earlier
review or grade. It carries no author advocacy, plans or sibling verdicts.

**Premise list from the frozen bytes.** The statement links L47 (the cocycle
objects), L497 (the blocks in (ii) and the floor in (iii)) and L498 (the
decay bound in (iii)). The proof uses L47 (i), (iii) and (iv), L497 (i) and
(iii), and L498 (b)–(c). L48 appears only inside the premises' statements,
and L115 proves its own b-blindness in (v). The list is complete.

**Extraction against the tree.** On 2026-10-07 at about 20:33 UTC, the
extraction's statement field equals the card's `statement:` field exactly
(5,123 characters). Its proof section equals `_proof.md` on every nonblank
line. `_proof.md`, `evidence/main.py` and `evidence/util/fragments.py` carry
modification times from the freeze date, before the review began. The
extraction holds only the allowed cut.

## 2. Filing and independence

**Late verbatim filing — ruling.** A report written inside the blind cycle
and filed verbatim afterwards by the commissioner meets the contract. The
contract governs what the report contains and how its author was isolated.
It does not govern who writes the bytes to disk. Assembling inputs and
filing are clerical work the commissioner may do. Four facts support the
ruling:

- The text is verbatim (see Filing facts above).
- The text was written inside the blind cycle. Its frontmatter is dated
  2026-10-07T20:03:35Z and it records its dependency reading at 19:58Z.
  The reviewer's legs were written between 20:00 and 20:03 UTC. Every
  number the report quotes matches the filed `.out` files: the window
  counts 513 and 257, the rates 1.902376, 1.896229, 1.905252 and
  1.99850942, the B1 rates, and the B5 logs −653.6 and −1283.4.
- By a content test, nothing in the report could only have come from the
  first grade, which began at 20:06 UTC. The report's F2 rests on its own
  leg `r4_vacuity.py`, written at 20:02 UTC. The report never cites the
  first grade's 1998/1000 computation.
- Nothing mathematical was changed in filing.

**The first grade's conditions.** The first grade required "a fresh blind
refutation-charge review under a repaired assignment, with its report filed
in full at its named path, and then a fresh grade". Its VOID rested only on
the missing file. It found the assignment complete, so no assignment repair
was owed. The cycle was already a fresh blind review of the repaired
statement. Its report is now filed in full at the named path, and this is the
fresh grade. As a grader distinct from the first, I rule that condition met
in substance for this cycle. The first grade's other conditions stand for its
own record: that grade warrants no tier, and the code legs were unreported
until this filing. This ruling does not change the outcome, because no tier
is asserted here for a separate reason.

**Independence record.** The reviewer is a fresh-context session, not the
author, given only its assignment. The report states what was read and that
the subject stayed unchanged. It discloses four exposures. I rule all four
immaterial by the content test:

1. L115's own `wiki/standing.md` row (proved, tier 1) was printed beside the
   premise rows. This is the card's tier, which is outside the subject. It
   has no mathematical content. Nothing in the report follows it, and the
   report's attacks run against the claim's standing: it files F1 and F2 as
   false literal readings.
2. A directory listing showed the earlier review folders' file names. No
   contents were read, and no attack tracks those names.
3. The first lines of `wiki/lemmas.md` showed the unrelated L1 and L2
   statements.
4. A `git status` was issued against the host rule. Its output was discarded
   unread, and nothing was changed. This was a breach of procedure, not an
   exposure of excluded content.

The reviewer also read `_proof.md` itself to confirm it matched the
extraction. That file carries no standing or tier, so this is no exposure.
Exposure 1 is excluded text that reached the reviewer. So the filed record's
index page should state it with this ruling, and so should the card's
Standing paragraph if the card cites this record.

## 3. Contract parts

- **Subject block:** role, model, independence facts, paths, freeze date,
  scope and convention, code paths and rerun lines. Present.
- **Independence section:** separation, material read, subject unchanged,
  exposures. Present.
- **(a) Restatement:** in the reviewer's own words, with every quantifier,
  the scope conditions of (ii) (k >= 1; 1 < num/den <= 2 for the upper) and
  (iii) (m = 3, conditional, certified set), and the convention. Present
  and faithful.
- **(b) Checklist verdicts:** every canonical mode, the Collatz-specific
  2-adic mode and every named pattern each gets a verdict, with
  inapplicable items marked. Present. Under "Extremal claims" it records F2
  as a finding. That finding is a failure under the pattern. The report
  read it as wording, and I do not (see Grade).
- **(c) Weakest steps:** the (ii) upper chain with its remainder, the (iii)
  share algebra, and the Terras lift. Each is re-derived. Present.
- **(d) Strongest attack:** the certificates by a disjoint route (failed),
  and the literal status sentences ("succeeded on the wording only"), with
  exact witnesses. Present.
- **(e) Dependencies:** consumed rows re-derived from the frozen bytes, and
  the reading at 2026-10-07T19:58Z: L47, L497 and L498 are each proved,
  tier 1, with no stale mark. Present.

## 4. Reruns

All reruns were from this worktree on 2026-10-07.

- `evidence/main.py` in full mode passes 37/37 checks in about 3 s. With
  `--quick` it passes 20/20.
- `r4_windows.py`, `r4_bounds.py` and `r4_vacuity.py` each exit 0. Each
  output is byte-identical to its filed `.out` file.
- `grader_2_check.py` (new, in this folder) exits 0 in about 2 s. Its route
  is the windows collected from the actual driving word for j < 20000
  (exactly L + 1 at both multipliers), with column sums by a backward
  survival-path recursion. The reviewer's route is forward matrix products,
  and the first grader's is unit vectors pushed forward. Rerun from the
  repository root:
  `uv run --no-sync python wiki/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_4/grader_2_check.py`.

## 5. Re-derivations

- **(i).** The excess moves are −1 at (jump, even), 0 at (jump, odd) and
  (non-jump, even), and +1 at (non-jump, odd). So dips happen only at
  jumps from excess 0, and escapes only at non-jumps from excess E. The
  truncation therefore counts exactly the confined words. The two dropped
  flows are disjoint, which gives the ledger. Each dropped word has a
  confined parent with a kept sibling, so S_E is nondecreasing in k. The
  gate holds because i − nu(i) has increments 1 − s_i in {0, 1}.
- **(ii).** S_E(j + L) = 1^T W_E(w) g_j lies between mincol·S_E(j) and
  maxcol·S_E(j). Write k − 1 = tL + r. Then
  q^{tL} 2^r = q^k q^{−1} (2/q)^r <= q^k (2/q)^L, using 1 < q <= 2 and
  r < L. For the lower bound, tL >= k − L. The certificates re-pass at
  m = 3, L = 512: the uppers 7/4, 28/15, 17/9 and 243/128 pass at
  E = 2, 4, 5, 6. 19/10 fails as an upper at E = 7, passes as a lower at
  E = 12, and fails as a lower at E = 8.
- **(iii).** Telescoping L47 (iv) over (J, 2J] gives
  N(J)/2^J − N(2J)/2^{2J} = sum of g_(j−1)(0)/2^j over the jumps. L497
  gives N(J)/2^J >= (10/19)^512 (19/20)^J = c u^J. L498 gives
  N/2^k < (966/1000)^k = (483/500)^k. The step factor is
  19·500^2 = 4,750,000 > 4,665,780 = 20·483^2. P(18409) holds and
  P(18408) fails. There are at most J jumps in (J, 2J], which gives (*).
  Shed_E(j) is the truncated excess-0 entry, so it is at most
  S_E(j − 1) <= (2/q)^512 q^{j−1}. Dividing by (*) gives
  (2/q)^512 (19/10)^512 J (q/2)^{j−1} (20/19)^J. Since q/2 < 1 and
  j − 1 >= J, this is at most the stated closed form with base 10q/19,
  which is below 1 exactly when q < 19/10. This is checked exactly at
  J = 30 for every j in (J, 2J] and every certified upper. The E0 = 12
  incompatibility follows from the E = 12 lower certificate at 19/10.
- **(iv)–(v).** The balanced ray has a_1 = 1 = nu(1) and then follows the
  jumps. I checked it at excess 0 through k = 5000 for both multipliers.
  3^12 > 2^19 and 5^7 > 2^16. The ray is realized only by classes mod 2^k;
  no infinite integer orbit is asserted, so there is no 2-adic transfer.
- **F2 (decisive).** At m = 5, L = 256, E = 32, 2/1 passes, 511/256 fails
  and 1999/1000 passes, all exactly. The resulting bound
  S_32(k) <= (2000/1999)^256 (1999/1000)^k holds against the true S_32(k)
  at every k <= 4000, and at k = 4000 it is below the trivial 2^{k−1}. The
  first grade's `grader_check.py` adds that 1998/1000 fails. So the exact
  window rate at L = 256 lies in (1.998, 1.999), strictly below 2.
- **F1 (ruled not a refutation).** At every jump j <= 400, for both
  multipliers, the height E = (j−1) − nu(j−1) has Shed_E(j) = g_(j−1)(0),
  so the share is exactly 1. A decay bound with E-independent constants is
  therefore false. But the statement's own "Uniformity failure, witnessed"
  sentence and its "sup_E" remark fix the term's meaning: anti-coverage for
  every E, with E-dependent constants. Under that meaning, OPEN is
  accurate. The term must still be defined in any repair.
- **F3–F5.** These do not bear on the verdict. F3: the proof's m = 5
  paragraph supports a non-claim. F4: read as a sufficient condition, the
  "reopen" remark is not false. F5: the subsequence is computable (an
  argmax over each (J, 2J]), not closed-form, and "explicit" is loose.

## 6. Dependency standing at grading

From `wiki/standing.md` on 2026-10-07, L47, L497 and L498 are each proved,
tier 1, with no stale mark. This matches the report's reading. The reading
is recorded only, since no tier is asserted.

## 7. Conditions

- No tier from this record. L115's statement as frozen on 2026-10-07 holds
  no tier from any record. The card is author-recorded until a valid
  acceptance, and its tier field and Standing must say so. Its Standing must
  not cite this folder as an acceptance.
- The integrator records the defect on the card. The clause "L = 256 is too
  short to separate from 2" in part (ii) is refuted-as-stated. The exact
  witness is maxcol_32 · 1000^256 < 1999^256 at m = 5, L = 256
  (`r4_vacuity.py`, `grader_2_check.py`). Every theorem of parts (i)–(v)
  survives.
- The repair replaces that clause with a true one. One option: "vacuous: no
  rung of the threshold ladder below 2 passes at L = 256". Another is to
  record the exact passing rate. The same repair defines "uniform-in-E" in
  part (iii) (F1), for example as "for every E >= 0, with E-dependent
  constants; a bound with E-independent constants fails by part (i)". Any
  repair inside the `statement:` field is a new frozen subject, and a tier
  needs a fresh blind refutation-charge review of the repaired statement and
  a fresh grade.
- Related verdict to inspect (flagged, not ruled). The third review's
  report read this same clause at ladder resolution: "maxcol·256^256 ≥
  511^256, so 2/1 passes and 511/256 fails — 'vacuous: too short to
  separate from 2' is exact". That is the neighboring-quantity check the
  extremal pattern rules out, and its acceptance covered that text. The
  integrator should reassess, under "Grading and claim standing", what that
  record warrants for the clause.
- This record's index page states exposure 1 and the immateriality ruling
  in section 2. It also lists the late verbatim filing with its date and
  time: 2026-10-07, 20:31 UTC, by the commissioner, after the first grade.
- The first grade stays filed as its own judgment (VOID on the absent
  report). This grade does not edit it.
