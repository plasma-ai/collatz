---
name: theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_2/grade
title: 'Grade: L259 (packing consumption cadence), second refutation-charge review'
desc: |
  Grade of the 2026-10-07 refutation-charge whole-claim review of the
  repaired L259 statement, by a separately spawned fresh-context grader
  (Claude Opus 5.5): assignment and extraction checks, the verbatim
  filing, the contract and independence record with the content test,
  reruns of the author evidence and the reviewer's legs, the grader's
  own exact-rational spot-check, and L63's standing. Grade PASS, verdict
  refutation-failed warranted, tier 1 asserted with conditions.
tags: []
sources: []
created: 2026-10-07T21:18:43Z
updated: 2026-10-07T21:18:43Z
---

# Grade: L259 (packing consumption cadence), second refutation-charge review

***

Grader: separately spawned fresh-context session, Claude Opus 5.5 (model
`claude-opus-5-5`). Distinct from the author and from the reviewer; given
only this grading assignment.

- **Report graded:** `report.md` in this folder (reviewer: fresh-context
  session, Claude Opus 5.5; verdict refutation-failed), with the
  reviewer's `independent_legs.py` and `output.txt`. Filing facts: the
  session's tool harness did not let the reviewer write report files, so
  the reviewer returned the report's full text as its assignment asked,
  and the commissioner filed that text as `report.md` on
  2026-10-07T21:09Z. The returned text is kept outside the repository
  for comparison. When this grader first compared them, the filed file
  was byte-identical to it. At 2026-10-07T21:12:43Z, during this
  grading, the wiki tool's update pass changed two lines: the `updated:`
  stamp (21:06:30Z to 21:12:43Z) and the heading, which it set from the
  frontmatter title. No other byte differs. The
  code and its output were written by the reviewer in this folder at
  2026-10-07T21:05Z.
- **Subject:** the `statement:` field of
  `wiki/theory/wall/drift/L259_packing_consumption_cadence/_index.md`
  with its in-statement convention, as carried in the commissioner's
  extraction built at 2026-10-07T20:58:51Z (the card file last changed at
  20:41:51Z that day);
  `wiki/theory/wall/drift/L259_packing_consumption_cadence/_proof.md` and
  `wiki/theory/wall/drift/L259_packing_consumption_cadence/evidence/main.py`
  as of 2026-10-07 (unchanged since 20:36:32Z); the premise L63's
  statement field
  (`wiki/theory/wall/drift/L63_quantified_drift_floor/_index.md`) and its
  `wiki/standing.md` row; library sources: none.
- **Law read:** `docs/verification.md` in full and `docs/anatomy.md`
  section "Tiers", as of 2026-10-07.

## Grade: PASS

## Tier asserted: 1

Refutation failed and the contract is met. This PASS on a
refutation-charge whole-claim review whose verdict is refutation-failed
is the tier-1 acceptance of the L259 statement field as frozen on
2026-10-07 (the subject above). The card records the tier citing this
grade and asserts none of its own. No Lean declaration is involved, so
tier 2 is not in question. The assertion is read at its filing and is
subject to the conditions at the end.

## (1) Assignment check

The assignment as given to the reviewer carries all seven parts:

1. A refutation charge.
2. The claim (the whole statement field with its in-statement
   convention) and the consumed premises, L63. I derived the consumed
   list again from the frozen bytes. The proof's only premise call is
   L63(ii) with k_p = p. "L29 terrain" stands for the fact that a
   repeated value makes an orbit eventually periodic, hence bounded,
   which the proof states and which L63(ii) itself names as its
   hypothesis. "L92 terrain" is re-derived in one line of the proof.
   L31 appears only inside L63's statement. The list is complete, and
   it matches the card's `depends_on: [L63]`.
3. The exact subject, frozen on 2026-10-07, with the extraction path. I
   compared the extraction with the tree. Its statement field equals the
   card's `statement:` field byte for byte, its proof equals the body of
   `_proof.md`, and its L63 statement equals L63's `statement:` field.
   The L63 row it carries matches `wiki/standing.md`. It carries none of
   the card's Standing, Status, History or Roadmap text, and no tier.
4. `docs/verification.md` whole and `docs/anatomy.md` "Tiers".
5. The durable home, this folder.
6. Dependency standing at verdict filing.
7. A single claim and a fresh blind cycle on a repaired statement.

Exclusions. The assignment supplies no plan, motivation, advocacy,
sibling verdict or earlier review. Item 7 says only that the statement
was repaired. That is correct and needed: a change to the `statement:`
field makes a new frozen subject, which takes a tier only from a fresh
blind review. It is a first cycle on the new subject, so the
second-cycle rules (earlier attacks supplied, disjoint attacks required)
do not apply, and withholding the earlier record kept the review blind.

One deviation from the documented cut. Item 3 of "Independence and the
assignment" says a claim-card extraction carries the `statement:` field
"with its Conventions and Scope paragraphs". This extraction carries the
statement field alone. I rule the deviation immaterial to the verdict,
and I scope the warrant to match. Under `docs/anatomy.md` the
`statement:` field is the exact prose with its conventions named, and
this one is self-contained: it fixes the map, R_j, y_j, P_p, the
schedule, the divergence hypothesis and the one-directional reading.
I read both omitted paragraphs. The Conventions paragraph restates the
Syracuse frame and k_p = p, the rational e-enclosures (also in the
proof), the L92 re-derivation (in the proof) and an unconsumed L134
pointer. The Scope paragraph restates the no-realizability and
not-fired-admits-nothing clauses that the statement field already
carries. Neither paragraph adds a hypothesis, a convention or a
restriction that changes the meaning of the statement field. So the
reviewer saw the whole claim. The two paragraphs' own further sentences
are not covered by this grade (condition 4).

## (2) The verbatim filing

The reviewer, not the commissioner, wrote the report. The commissioner
acted only as custodian. I compared the filed `report.md` with the
retained returned text and found them byte-identical before the wiki
tool's pass. After it they differ only in the two generated lines named
above. Neither line is mathematical content, a verdict or an
independence fact, and both are mechanical maintenance by the
repository's own tool. The contract asks for a report from an
independent reviewer, filed durably in the claim's verification home,
with its code. It does not ask that the reviewer's own process write
the file. A report written during the blind cycle, returned whole and
filed verbatim before grading meets the contract, provided the filing
is shown faithful. That is shown here. The reviewer's code and output
were written by the reviewer itself in this folder before the report
was returned, and they run as the report says (section 6).

## (3) Contract check

Every part is present and identifiable:

- A subject block: the reviewer's role, model and independence facts;
  the frozen subject by repository paths and date; the claim scope and
  convention; the code location with rerun instructions and runtime.
- An Independence section: the separation from authorship, the material
  allowed and read, the material not read, the one exposure, and the
  fact that the subject stayed unchanged.
- (a) A restatement that keeps the quantifiers, the p >= 1 range, the
  divergence hypothesis, the schedule definitions and the
  one-directional reading.
- (b) Item-by-item verdicts on all seven canonical failure modes, the
  Collatz-specific 2-adic item, all twelve named patterns and the two
  neighbouring disciplines. Inapplicable items are marked as such.
- (c) Three weakest steps, re-derived: the L63 transfer, (ii) for every
  A and j_0, and two-ahead never firing at any M.
- (d) The strongest attack, in three parts, each with its outcome and
  witness.
- (e) Dependencies, with the reading used and its date.
- Six numbered findings and the verdict, written in full as
  refutation-failed.

One reproducibility gap belongs to the record, not to the contract. The
report names the subject "as of 2026-10-07" without a UTC time, although
the card file changed that day. This grade supplies the times (see
Subject above), and condition 3 carries them to the filing page.

## (4) Independence check

The reviewer is a fresh-context session given only its assignment. It
is not the author and did not help construct the claim. Its read set
was the extraction, `evidence/main.py`, the body of `_proof.md` (checked
against the extraction), `docs/verification.md`, `docs/anatomy.md`
"Tiers", four exact rows of `wiki/standing.md` (L63, L29, L31, L92), the
`syracuse` definition in `tools/core/maps.py` (which the statement names
as fixing the map), and one dependency line of `pyproject.toml`. It
reports no broad search and no message after the assignment. It did not
read the card or the evidence index, and it did not read L259's own
ledger row. I checked that neither `docs/verification.md` nor
`docs/anatomy.md` nor `tools/core/maps.py` mentions L259.

The one exposure is a directory listing showing the name of the earlier
record folder `refutation_review`, with no content read. The proof's own
mention of a superseded draft is part of the subject.

Content test. I compared the report with the earlier cycle's record,
which I may read as grader. Four of the six findings (F1, F2, F3, F5)
cover the same surfaces as earlier findings. Every one of them is
derived in the report from the subject and backed by the reviewer's own
code, with its own witnesses. Some of those witnesses appear nowhere in
the earlier record: the kill at 82705 against the 1649/1000 budget; the
cover counted at stretch start as 1 of 61 marks with sup 1.7948, where
the earlier record counted 37 of 61 stretches; and the two-ahead
ratios 0.5767 and 0.5027. These are the natural attack surfaces of
this statement and of its evidence program. The report also misses
three of the earlier findings and adds one of its own (F6). Nothing in
the report could only have come from excluded material, and neither the
direction nor the strength of an attack followed it. The exposure is
immaterial, and the review is independent.

## (5) Re-derivations

I re-derived the load-bearing steps from the extraction, the evidence
program and the premise.

1. **The ledger (i).** One block gives 2^{S_{j+1}} x_{j+1} =
   2^{S_j} (3 x_j + 1). Dividing by 3^{j+1} gives y_{j+1} = y_j +
   2^{S_j}/3^{j+1} = y_j + 1/(3 R_j), and y_{j+1}/y_j = 1 + 1/(3 x_j).
   So P_p is the product of (1 + 1/(3 x_j)) over j < p. That is L63's
   packing product at the C-cut just after the p-th odd step, where
   k_p = p. A repeated value closes a cycle, so a divergent orbit has
   pairwise distinct values, which is exactly the hypothesis of L63(ii).
   L63(ii) gives E_p <= 1/2 + (1/6) log p for p >= 1, so P_p <= e^{1/2}
   p^{1/6}. The display follows by telescoping. At p = 0 it would read
   0 <= -3 x_0, which is why the repair to p >= 1 was needed. The dwell
   count follows because each j with R_j <= 6^V contributes at least
   6^{-V}.
2. **The path-cap floor (ii).** Since j^{-5/6} decreases, the sum over
   j_0 <= j < p is at least 6 (p^{1/6} - j_0^{1/6}). A cap rider
   therefore consumes at least (6 x_0/A)(p^{1/6} - j_0^{1/6}). The budget
   is below x_0 (4.947 p^{1/6} - 3). For 0 < A < 2000/1649 we have
   6/A > 4.947, so the inequality fails once p^{1/6} exceeds
   (6 j_0^{1/6}/A - 3)/(6/A - 4.947). That is an explicit p*, and x_0
   cancels. For A = 9/10 and j_0 = 1 this bound gives p <= 95, which is
   consistent with the stated 73 and the true first kill at 33. The
   threshold direction is right: 2000/1649 < 2 e^{-1/2}, certified with
   a rational bracket of e^{1/2} of width 7e-42.
3. **Two-ahead never fires (iii).** The minimality of u_{m+1} gives
   2^{u_{m+1}} >= (36 q_m)^{5/6}/c. Stretch m therefore consumes at most
   5 c q_m^{1/6} 6^{-10/6} x_0. Summing the geometric series, and using
   (6 - 1)/(6^{1/6} - 1) = 6^{5/6} g(6), the consumption through M is
   below c g(6) 6^{-5/6} q_M^{1/6} x_0. The budget is at least
   x_0 (3 e^{1/2} q_M^{1/6} - 3). With rational brackets, the gap
   coefficient is at least 1.35855, and q_1^{1/6} > 88, so the margin
   exceeds 119 > 3 at every M >= 1. This agrees with the report's (c)3.
   It also shows that the proof's sketch (6^{5/6} > g(6)) omits a factor
   c/(3 e^{1/2}) of about 1.00017, which the margin absorbs.
4. **The firing marks.** M* = 2 and K* = 2 are minimality claims, so I
   audited them in the claim's own units, consumption against budget.
   At M = 1 the full consumption is below the lower budget (ratio
   0.8393), so no test fires there. At M = 2 the endpoint-dropped
   consumption exceeds the upper budget (ratio 1.0876). Firing holds at
   every M in [2, 60]. For the decade staircase, k = 1 is not fired and
   every k in [2, 56] fires.
5. **The brackets and counting legs.** I checked each per-term bracket
   of (iv) as an integer sixth-power comparison. The bounds 6^{-i/6} >
   (74, 55, 40, 30, 22)/100 sum to 221, so g(6) > 3. The bounds
   10^{-i/6} < (69, 47, 32, 22, 15)/100 sum to 185, so g(10) < 3. The
   upper brackets (75, 56, 41, 31, 23)/100 sum to 226, so g(6) < 3.26.
   And 445^6 < 6^5 100^6. For (v), at most (X + 1)/2 distinct odd values
   are <= X, so 10 q_m > 2^{u_m} + 1 kills the value band; it holds for
   every m <= 60. The odd harmonic sum stays below the shadow at all
   four p. At p = 10^6 this uses only H_odd <= 1 + (1/2) ln(2p - 1) <
   8.5 and p^{1/6} = 10. The 703 exhibit has 12 steps with R <= 1,
   values 703 down to 5, all distinct.

## (6) Reruns

All reruns were made on 2026-10-07 from the repository root of the
worktree.

- `evidence/main.py`: "ALL CHECKS PASS (25 checks)" in full mode and
  "(20 checks)" with `--quick`, each in under half a second.
- `independent_legs.py` (the reviewer's): exit 0 in about seven seconds,
  with output byte-identical to `output.txt`.
- `grader_spot.py` (mine, in this folder, sharing no code with either
  program): exit 0 in about two seconds, with the output kept in
  `grader_spot.py.log`. Its route differs from both of the others. It
  uses exact rationals only. e^{1/2} is bracketed by a Taylor partial
  sum with its remainder bound. Roots are integer floor and ceiling
  roots found by bisection. The orbit ledger is checked through the
  classical closed form 2^{S_p} x_p = 3^p x_0 + sum 3^{p-1-j} 2^{S_j}.
  The path-cap sums use per-term rational brackets of j^{-5/6}. It
  reproduces q_0 = 78007953752, the bit-rounding r in [1.000000,
  1.994794], every stated kill, the true first kills 2, 224, 33 and
  82464, M* = 2, K* = 2, the two-ahead not-fired sweep with the full
  consumption at every M <= 60, the all-M bound, every bracket, the
  counting legs and the 703 exhibit. Rerun with
  `uv run --no-sync python wiki/theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_2/grader_spot.py`.
  Its polynomial-identity check cannot fail; it only restates the
  identity, and no verdict rests on it.

## (7) The findings

I agree that none of F1 to F6 refutes a sentence of the statement or
breaks the proof.

- **F1.** The stated p* (225, 73 and 84372) are certified kill points,
  not first contradiction depths. The statement says only that each A
  "dies at" p*. The proof's "first p*" is the first firing of the
  certified lower sums, which is exactly what the evidence computes. A
  rider on [j_0, p*) also rides every shorter prefix, so an earlier kill
  contradicts it too. Confirmed: the true first kills are 33, 224 and
  82464.
- **F2.** The cover certificate names the unrounded coefficient
  6^{5/6}/c = 0.89974, and under that reading the cover holds on every
  stretch. The bit-rounded peaks are not covered at stretch start.
  Nothing in the statement uses the cover to exclude reading (iii).
  Confirmed as a wording point.
- **F3.** Confirmed in `evidence/main.py`. The two-ahead loop runs over
  `range(1, len(depths) - ahead)`, which is M = 1..59. The statement's
  M <= 60 is true by both independent legs.
- **F4.** Confirmed. The author's not-fired checks use the
  endpoint-dropped consumption against the upper enclosure 1649/1000.
  They report the test's own outcome but do not certify that the
  consumption stays below the true budget. Both independent legs
  certify that.
- **F5.** Confirmed. (iv)'s factor is leading order, and every verdict
  rests on exact sums or the all-M bound.
- **F6.** Confirmed: 2^180 * 5 - 1 has bit length 183.

The grader's own observations, all non-refuting:

- **G1 (evidence label).** The asymptotic check in `evidence/main.py`
  tests `75 + 56 + 41 + 31 + 23 < 245`, which certifies only g(6) <
  3.45, while its label names 326/100. The statement's "326/100 > g(6)"
  is true: the same upper brackets sum to exactly 226 (`grader_spot.py`
  leg E), and the reviewer's leg 6 also certifies it. The reviewer's (b)
  did not record this gap. The verdict does not depend on it.
- **G2 (statement wording).** The dwell-count display carries no
  "p >= 1" of its own. It follows "hence" from the p >= 1 display, so it
  is read in that range, as the reviewer's restatement does. At p = 0 it
  would read 0 <= -3 x_0 6^V.
- **G3 (card body, outside the subject).** The card's Conventions
  paragraph says each e-enclosure direction is "used only where its
  sign certifies". That is not true of the evidence's not-fired checks
  (F4) until the F4 repair is made.
- **G4 (card body, outside the subject).** The card's Scope paragraph
  says "every value-space shadow of the packing cap is dominated by
  plain counting". That is broader than (v), which tests four values of
  p and the value band at m <= 60. This grade does not warrant it.
- **G5 (card standing).** The card's Standing paragraph currently reads
  the 2026-10-07 statement repair as an edit to reviewed bytes under
  the 2026-09-18 acceptance. Under "Grading and claim standing", any
  change to the `statement:` field makes a new frozen subject that the
  earlier record does not warrant. The tier of the repaired statement
  rests on this grade.

## (8) Dependency standing

L63 is the one consumed premise. Its row in `wiki/standing.md`, read at
this grade on 2026-10-07 (after the ledger file's 21:11:46Z
regeneration), is `| L63 | quantified drift floor | wall | proved | 1 |
|`: tier 1, no `standing: stale` mark. That matches the frozen row and
the reviewer's reading. L92 (tier 0) is re-derived, not consumed. L29 is
at tier 1. Report part (e) passes.

## Conditions

1. **Premise tier.** This assertion is read at its filing and requires
   L63 at tier 1 with no `standing: stale` mark in the live ledger when
   it lands. If L63 is later refuted or returns to open, L259 becomes
   stale. If L63 later falls to tier 0 for want of a retained record,
   this acceptance stays in force and the card discloses L63's live
   standing.
2. **Card standing.** The card records tier 1 citing this grade and
   `report.md`, and asserts none of its own. It names the reviewer and
   the grader by role and model (each a fresh-context session, Claude
   Opus 5.5). It replaces the reading that the 2026-09-18 acceptance
   carried over the 2026-10-07 statement repair (G5). It states that the
   warrant covers the statement field, `_proof.md` and `evidence/main.py`
   as frozen on 2026-10-07, and not the card's Conventions and Scope
   paragraphs.
3. **Filing page.** This folder's `_index.md` (now a generated stub with
   `desc: ...`) states the subject by paths with the UTC times given
   above; the reviewer and grader by role and model; the verbatim filing
   by the commissioner, my byte comparison and the wiki tool's two-line
   change; and each file in the folder. The row in `evidence/verify/`
   matches.
4. **Outside the warrant.** The card's Conventions and Scope paragraphs
   were not reviewed in this cycle. Correct or qualify G3 and G4 in the
   card body; neither edit touches the `statement:` field.
5. **Repairs.** F1, F2 and G2 are wording in the `statement:` field. Any
   edit to them makes a new frozen subject that this grade does not
   warrant, so they are not to be applied under this acceptance. These
   four edits to `evidence/main.py` leave this acceptance in force if
   made exactly as written here and disclosed on the card:
   - **F3:** run the two-ahead loop through M = 60, keeping its label.
   - **F4:** make each not-fired check compare the full consumption
     with the lower enclosure 1648/1000.
   - **F6:** describe the anchor 2^180 * 5 - 1 by its bit length, 183.
   - **G1:** replace `< 245` by `<= 226`.
