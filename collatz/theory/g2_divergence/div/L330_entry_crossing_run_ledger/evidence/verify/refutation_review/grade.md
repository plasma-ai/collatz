---
name: theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review/grade
title: Grade of the L330 refutation-charge whole-claim review
desc: |
  Grade of the L330 refutation-charge review as of 2026-09-18T12:20:51Z by
  a separately spawned fresh-context session (Claude Fable 5.1): contract
  and independence checks, the disclosed exposure ruled immaterial, reruns
  of the author evidence, the reviewer's checks and seven planted
  controls, a third-route re-derivation of clauses (a) to (e), an exact
  sizing of the (e) display defect, the ruling on the undeclared L327
  citation; grade PASS, tier 1 on the filing conditions in the last
  section.
tags: []
sources: []
created: 2026-09-18T13:30:00Z
updated: 2026-09-18T13:30:00Z
---

# Grade of the L330 refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Distinct
from the author and from the reviewer; given only this grading assignment;
received no messages; delegated nothing; edited nothing under the worktree or
the main checkout.

- Report graded: `report.md` in this folder (reviewer: fresh-context session,
  Claude Fable 5.1; verdict refutation-failed), with the reviewer's
  `reviewer_checks.py` beside it and its seven planted controls `p1_*` ..
  `p7_*` under `planted/`, filed as unified diffs against the frozen
  `evidence/main.py` with their recorded outputs.
- Subject: L330 (entry/crossing ledger and run reformulation) frozen on
  2026-09-18T12:20:51Z, read from a read-only worktree of the repository as
  it stood on that date, with a clean status before and after every rerun.
  Paths:
  `collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index.md`
  (statement field; the card body was read by the grader only for the
  verifier-quotation check in section 3), `.../_proof.md`,
  `.../evidence/_index.md`, `.../evidence/main.py`; premise statement fields
  of L325 (`.../L325_divclose_equivalence_package/_index.md`), L329
  (`.../L329_inblock_dwell_rigidity/_index.md`) and the proof-cited L327
  (`.../L327_occupancy_criterion_capacity/_index.md`); rows L325, L329, L330,
  L327 of `collatz/standing.md` and `collatz/lemmas.md`; `tools/` at the same
  revision.
- Law read: `wiki/verification.md` (Independence and the assignment; Report
  contract; Grading and claim standing; Audit checklist; Collatz-specific) and
  `wiki/anatomy.md` `## Tiers`, both as of 2026-09-18T12:20:51Z.
- Grader's own code: `grader_check.py` beside this grade (standard
  library only, exact integers and Fractions; `python3 grader_check.py`,
  exit 0 iff all grader checks pass, about 0.6 s).

## Grade: PASS

Verdict accepted: **refutation-failed** for the frozen statement field of
L330, clauses (a) to (e) with the bracketed map convention, as of
2026-09-18T12:20:51Z. Tier asserted: **1**, effective on the conditions in
section 5. Tier 2 is not applicable: L330 has no Lean declaration, so no
clean-checkout Lean gate condition arises.

## 1. Contract check

Every required part is present and identifiable; nothing is void.

- Subject block: reviewer role and model, charge, frozen revision (short and
  full id), extraction folder, repository-relative paths for statement,
  proof, evidence index, evidence program, three premise statement fields and
  the standing rows, exact claim scope and convention, read set, not-read
  list, independent code location with rerun line, author rerun line with
  measured times. Present.
- Independence section: separation from authorship, allowed and actually read
  material, subject unchanged (HEAD resolves; `_proof.md` and `main.py`
  diffed byte-identical), one exposure disclosed with its content and timing.
  Present.
- Attacks: twelve numbered attacks, each with method and outcome. Present.
- (a) Restatement: all five clauses restated with every quantifier, the
  distinct-values and divergent-orbit scope conditions, the conditional form
  of (e), and the convention. Present; checked clause by clause against the
  `statement:` field (see section 3).
- (b) Checklist verdicts: each of the seven canonical failure modes, each of
  the eleven named patterns, the Collatz-specific 2-adic item, and the two
  neighboring disciplines carry an explicit verdict or an explicit
  "inapplicable". Present.
- (c) Weakest steps: three re-derived ((b) corollary count, (c) alternation
  and excursion identity, (e) geometric tail). Present.
- (d) Strongest attack: the (e) all-j display, with the size of the gap and
  why it is not a disproof; the (a) strictness attack second. Present.
- Findings: six, numbered, each with severity and load-bearing status.
  Present.
- (e) Dependencies: L325, L329 classified clause by clause with the standing
  reading used; L327 disclosed as a proof-cited undeclared tier-0 row and
  classified; L343 recorded as not consumed. Present.
- Verdict: written in full as refutation-failed. Present.
- Limitations: present. Independence facts: present.

I verified the extraction the reviewer read against the frozen bytes:
`_proof.md` and `evidence/main.py` are byte-identical to the files as they
stood on 2026-09-18T12:20:51Z; `evidence/_index.md` differs only by the
omitted nine-line `evidence/verify/` paragraph the preparer note declares;
the statement field in `statement.md` equals the card's `statement:` field
(whitespace-normalized); `standing_rows.md` equals the four frozen
`collatz/standing.md` rows; the premise files carry the L325, L329 and L327
statement fields. The extraction is the subject the contract prescribes and
nothing else. The assignment's declared premise list (L325, L329) omitted the
proof-cited L327; the preparer supplied it and the reviewer disclosed it; the
omission is resolved in section 4.

## 2. Independence check

Judged from the report's disclosures and by the content test.

- The reviewer names its read set (the extraction folder, the two law pages,
  four `tools/` files) and states that no card body, research page,
  `evidence/verify/` folder, review or grade was opened, no tree-wide search
  was run, no message was received and nothing was delegated. Consistent with
  the report's content: every attack targets a clause or proof line of the
  frozen bytes.
- **Exposure and ruling.** After its attacks were designed, coded and run, the
  reviewer diffed the extraction's `evidence/_index.md` against the frozen
  file and saw the removed `verify/` paragraph: a description of an earlier
  round's second-route harness (run detection on 60 random seeds to 2^44,
  band-boundary probe to j <= 22, "Exit 0 = all attacks survived"). Content
  test: nothing in the report could only have come from that paragraph. The
  reviewer's run-detection route for (c) is the natural alternative to the
  author's crossing loop, which `main.py` itself names in a comment, and the
  statement's own (c) equates the two counts; its j = 0..22 band sweep is an
  ordinary exhaustive-loop cutoff; its seed family (all odd seeds below
  20000, thresholds to the orbit maximum) differs from the exposed leg's; and
  its six findings are of a kind the paragraph does not hint at (the card
  body, which the reviewer did not see, records the earlier round with "zero
  precision findings"). The reviewer's code (`reviewer_checks.py`, last
  written 07:06) predates the report (07:13), consistent with the disclosed
  timing. Neither the direction of any attack nor the strength of the
  refutation charge followed the exposed text. **Ruling: immaterial.** The
  filed record's index page and the card's Standing paragraph state the
  exposure and this ruling (condition 3).
- The reviewer's computational route is structurally distinct from the
  author's: bracket regrouped by block counts and checked on every prefix
  against the author's four whole-orbit sums; landing-set construction against
  forward band tests; entries-from-below by run detection against the crossing
  loop; congruence over all v <= 64 and all residues against v = 2..10 on
  B_2..B_8; planted controls of every evidence leg. Rerunning the author's
  program was done in addition.
- Frozen subject unchanged: the worktree held the repository as it stood on
  2026-09-18T12:20:51Z, clean, before and after grading.

No independence fact is unmet.

## 3. Mathematical check

I did not take the verdict on trust.

**Author evidence rerun** (Python 3.13.12, `PYTHONPATH` set to the worktree):
from the extraction, `main.py --quick` exit 0, 9 checks, 0.17 s; `main.py`
exit 0, 9 checks, 0.16 s; from the frozen tree, `main.py` exit 0, 9 checks.
The docstring's "~0.3 s (full)" is an over-estimate, as the report says.

**Reviewer checks rerun**: `python3 reviewer_checks.py` exit 0, all checks
pass; printed figures match the report (worst corollary slack 8/3 at j = 2;
165360 (orbit, j) pairs; landing sets {}, {5}, {11}, {17, 23} for j = 1..4).
The seven planted copies each differ from the frozen `main.py` by exactly the
one line the report names (confirmed by `diff`), and each exits 1 under
`--quick`.

**Grader's own spot-check** (`grader_check.py`, third route: odd points from
the charter map 3x+1, x/2 rather than `syr_step` or v_2 shifts; a random
family of 150 odd 48..60-bit seeds plus 2^k +- 1 for k = 20..40; closed-form
counts against brute force; reverse construction for (d); scaled-integer
lower bounds for the (e) sizing). All pass: U_j <= 2^{j-1}/3 + 4 on 9814
(orbit, j) pairs with every entry-from-below at v = 1, in the bottom band and
== 2 (mod 3), largest observed U_j/(2^{j-1}/3 + 4) = 0.2143, and the
unclaimed sharper U_j <= 2^j/12 + 2 also holds; the bottom band has exactly
2^{j-1} + 1 integers and 2^{j-2} odd ones, its coprime-3 odd count is at most
2^{j-1}/3 + 2/3, below the proof's intermediate (2^j+1)/6 + 2, and the block's
coprime-3 odd count is within 2/3 of 2^j/3 (j = 2..22 by enumeration, the
integer count to j = 40 by closed form); the telescoping identity, never-skip
and the excursion identity hold at every threshold on the random family, and a
block-skipping descent is exhibited; the reverse construction confirms (d)
for j = 2..12 and v = 1..12, the recovered x_0 being odd and returning x_1 with
valuation exactly v; the (e) exact rationals and the 79/80 certificate hold
and the planted 78 fails.

**Re-derivation of the two most load-bearing steps.**

1. **(b) corollary.** From odd x_0 < 2^j with v(x_0) >= 2 the next odd point
   is <= (3(2^j - 1) + 1)/4 < 2^j, so an entry-from-below has v = 1 and
   x_1 = (3x_0 + 1)/2 in [2^j, (3 2^j - 2)/2], inside the bottom band. Entries
   of distinct runs are distinct odd integers under pairwise distinctness. The
   band's odd integers are 2^j + 1, ..., 3 2^{j-1} - 1, exactly 2^{j-2} of them
   for j >= 2; every third is a multiple of 3, so at most 2^{j-2} -
   (2^{j-2} - 2)/3 = 2^{j-1}/3 + 2/3 are coprime to 3; by L325(b) at most one
   odd point of the orbit is a multiple of 3. Hence U_j <= 2^{j-1}/3 + 5/3 <
   2^{j-1}/3 + 4. (Sharper and unclaimed: 2x_1 = 3x_0 + 1 gives x_1 == 2
   (mod 3), so no entry-from-below is a multiple of 3 and U_j <= 2^j/12 + 1
   for j >= 2.) The comparison sentence needs the block's coprime-3 odd
   capacity: B_j has 2^{j-1} odd integers, of which floor or ceil of
   2^{j-1}/3 are multiples of 3, so the capacity is within 2/3 of 2^j/3; the
   ratio (2^j/6)/(2^j/3) = 1/2 gives "at most about half of a full block".
   Sound; the proof's "(2^j + 1)/2 integers" is a miscount that its true
   intermediate bound absorbs (Finding 2 confirmed).
2. **(c) crossing calculus.** With s_i = [x_i >= 2^j] eventually 1 (finitely
   many odd points below 2^j on a distinct-values orbit), the telescoping sum
   of s_{i+1} - s_i gives #up - #down = 1 - s_0, the stated dichotomy. From
   odd x <= 2^j - 1 the next odd point is at most (3x + 1)/2 <= (3 2^j - 2)/2 <
   2^{j+1}, so an upward crossing lands in B_j from a predecessor outside B_j
   and below 2^j: it is an entry-from-below, and conversely. Each maximal
   segment of points below 2^j is finite and is followed by a point at or
   above 2^j, so it ends in exactly one upward crossing: U_j = #up =
   #excursions exactly, for either initial position (the statement's "up to
   the initial position" is a harmless hedge). The statement's "< (3x+1)/2" is
   an equality at v = 1 (Finding 5 confirmed; the chain's conclusion is
   unaffected).

**(e) tail and the sizing of Finding 6.** For j >= j_1 the block-j hover mass
is at most H_j 2^{beta j} 2^{-j} < 6 2^{7/25} 2^{(7/25 + beta - 1) j}, a
geometric term with ratio below 1 exactly when beta < 18/25; the finitely many
blocks j < j_1 have finitely many odd points each, so the total is finite. The
clause's conclusion "< infinity" is proved. The statement's display writes the
bound with an unrestricted sum over j while the cap holds only for j >= j_1;
the proof's display (line 118) sums over j >= j_1 and bounds the prefix
separately by nothing in the displayed terms. I sized the gap exactly
(scaled-integer lower bounds, 96 bits): for beta = 7/10 the displayed block
term falls below 1/2 first at j = 194 and below 1/3 first at j = 223; the
all-j display (from j = 2) is nevertheless implied by L330's own premises
through the trivial per-block cap (at most 2^{j-1} odd points, mass <= 1/2)
for every j_1 < 1032, and is not implied by the premises alone from
j_1 = 1032 on; the corresponding thresholds are j_1 = 507 (beta = 17/25),
78 (beta = 1/2) and 20 (beta = 1/10). The statement's all-j right side for
beta = 7/10 is at most 514.7 from j = 2. So the report's (d) narrative
("for j_1 above roughly 200 ... the all-j display would be violated") reasons
block by block where the display is a total and overstates how soon the
display can fail; its classification is nonetheless right: the displayed
intermediate inequality is not established by the proof for a general
admissible (beta, j_1), it cannot be refuted (no divergent orbit is known),
and the clause's conclusion is proved. Finding 6 is a real statement-precision
defect; its repair is the proof's own form (condition 1).

**Finding 1.** On every orbit that reaches 1 the odd points are eventually
1, 1, 1, ... and both sums are +infinity, so the strict left inequality read in
the extended reals is false; the termwise and every-partial-sum brackets are
strict, and the "iff" holds in every case. The same convention appears in the
tier-1 premise L325(c). Convention-level; not load-bearing. Confirmed.

**Findings 2, 3, 5** confirmed as stated above (proof miscount absorbed;
"of block odds" loose but the ratio 1/2 correct under either normalization;
"<" for "<="). **Finding 4** is ruled in section 4.

**Verifier quotations (grader's check, outside the blind subject).** The
card's Standing paragraph as of 2026-09-18T12:20:51Z describes an earlier
review without a retained report and says it confers no tier; that is accurate.
The `evidence/verify/` index sentence "Exit 0 = all attacks survived" describes
the retained harness, which I ran from the frozen tree: it printed
`seeds=60, fails=0`. At filing the earlier description is subordinated to this
filed record (condition 3).

**Ruling on the verdict word.** No clause was refuted and no load-bearing step
is unproved: (a) to (d) and the conclusion of (e) survived the reviewer's
attacks and my own. The one sentence the proof does not establish as written,
the (e) display's unrestricted sum, is an intermediate bound stronger than the
proof's, which cannot be refuted and whose correct form is the reviewed proof's
display. That is a statement-precision defect recorded as a finding and
repaired at filing, not "proof defective; statement unresolved" for the claim.
refutation-failed is warranted.

## 4. Dependencies

Read as of 2026-09-18T12:20:51Z in the frozen worktree and in the live main
checkout, which is at the same revision at grading: L325 proved, tier 1, Lean
`Collatz.L325.claim`, `depends_on: []`, no stale mark; L329 proved, tier 1,
no stale mark (its acceptance as of 2026-09-18T09:03:29Z is not conditional on
L325); L327 proved, tier 0; L343 proved, tier 0. The only stale rows in the
table are L302 and L303, neither cited.

- **L325** is load-bearing through clause (b) (at most one odd point of a
  positive orbit is a multiple of 3), consumed exactly as stated in (b)'s
  corollary and (d); clause (c) is named only for the floor's definition in
  (a), which the proof re-derives; clause (a) (divergent implies pairwise
  distinct) is the elementary reading of (c)'s parenthetical. Tier 1: (e)
  passes.
- **L329** is load-bearing through clause (e) (H_j < 6 2^{(7/25)(j+1)}),
  consumed exactly as stated for j >= j_1 >= 2, and supplies the setting
  (blocks, runs, dwell, hover runs, L*(j)) as definitions well defined without
  any unproved assertion; clause (f) is cited only in the fence sentence.
  Tier 1: (e) passes.
- **L327(b), ruling.** The proof cites L327(b) (line 69) for the block's
  coprime-3 odd capacity ~2^j/3, used only in the comparison sentence of (b)
  ("density about 1/6 against capacity about 1/3: at most half of a full
  block"); the bound U_j <= 2^{j-1}/3 + 4 is derived without it. The cited
  fact is an elementary count, which the reviewer proved independently
  (attack 5, `reviewer_checks.py`) and this grade re-derives (section 3, item
  1; `grader_check.py`, exact for j = 2..22). The proof's validity therefore
  does not rest on L327's standing, and the comparison sentence's mathematics
  is proved on this record. Following the corpus's treatment of a cited
  elementary fact discharged by the reviewer's own proof (the L647 grade's
  handling of A1), (e) is satisfied; what remains is a declaration defect,
  resolved by condition 4. This grade is not conditional on L327's tier.
- **L343** is named only in the consumption ledger as consumed nowhere;
  confirmed. Not a dependency.

No consumed row was omitted from the assignment once the preparer's L327
supplement is counted; no dependency is pending.

## 5. Tier assertion and conditions

Under `wiki/verification.md` (Independence and the assignment; Grading and
claim standing) and `wiki/anatomy.md` Tiers, a PASS grade on a
refutation-charge whole-claim review whose verdict is refutation-failed is the
tier-1 acceptance. This grade asserts **tier 1** for L330 as frozen on
2026-09-18T12:20:51Z, with the (e) display read in the reviewed proof's form,
subject to these conditions at filing:

1. **Repair the (e) display and disclose it (decisive for the tier).** In the
   `statement:` field of `_index.md`, clause (e), replace the unrestricted
   "<= sum_j 6 2^{(7/25)(j+1)} 2^{beta j} 2^{-j} < infinity" by the proof's
   form: the hover mass of blocks j >= j_1 is at most
   sum_{j >= j_1} 6 2^{(7/25)(j+1)} 2^{beta j} 2^{-j} < infinity, and the
   finitely many blocks j < j_1 contribute finitely, so the total hover mass
   is finite. The card's Standing paragraph states that the statement field
   differs from the reviewed text as of 2026-09-18T12:20:51Z by exactly this
   precision repair, which weakens the display to what the reviewed proof
   proves and the report (Finding 6, part (c) item 3) and this grade verified.
   If the statement is left as reviewed instead, file the report and this
   grade with the verdict recorded but without the tier-1 mark, and say in the
   Standing paragraph that the display's unrestricted sum is not established
   by the proof for a general (beta, j_1) and that the tier waits on the
   repair. Findings 1 and 5 may be repaired in the same edit ("for every
   partial sum, hence for the totals with the left inequality strict when they
   are finite"; "<=" for "<" in (c)'s chain); each is then named in the same
   disclosure.
2. **File the record and reconcile standing in the same change.** Retain the
   report, this grade, the reviewer's `reviewer_checks.py` (standard library
   only; `python3 reviewer_checks.py`, exit 0 iff all reviewer checks pass) and
   the grader's `grader_check.py` under the card's `evidence/verify/` (one
   folder for this review, e.g. `refutation_review/`), keeping the
   earlier retained harness there labeled as a leg without a report. In the
   filed copies replace the worktree and scratch paths with the subject date
   (2026-09-18T12:20:51Z) and repository-relative paths, keeping subject date,
   paths, scope, dates and verdict unchanged. The planted copies
   need not be filed; the report's attack 11 names each plant. The card
   records tier 1 citing this grade and asserts none of its own; its Standing
   paragraph cites the frozen subject by its date (2026-09-18T12:20:51Z), the
   report and grade by filed path, and names reviewer and grader by role and
   model only; the description of the earlier unreported review is replaced by
   this filed record; the tier-1 roadmap item is closed; ledger and standing
   views are regenerated, never hand-edited.
3. **Exposure disclosure.** The filed record's index page and the card's
   Standing paragraph state that the reviewer saw the removed
   `evidence/verify/` paragraph of `evidence/_index.md` after its attacks had
   run, and that this grade ruled the exposure immaterial by the content test
   (section 2).
4. **L327 declaration defect.** Either derive the block's coprime-3 odd
   capacity inline in `_proof.md` (b) (one sentence: 2^{j-1} odd integers,
   every third a multiple of 3, so within 2/3 of 2^j/3) and drop or demote the
   L327(b) citation to a cross-reference, or add L327 to `depends_on` with the
   Standing paragraph saying the cited count is proved on this record and
   L327's tier does not gate this claim. The first is recommended. Any edit to
   `_proof.md` is disclosed in the Standing paragraph as a difference from the
   reviewed text as of 2026-09-18T12:20:51Z, with the reviewed mathematics
   unchanged.
5. **Recommended, not required.** Repair the proof's band count "(2^j + 1)/2
   integers" to "2^{j-1} + 1 integers" (Finding 2) and the "of block odds"
   normalization (Finding 3); soften the `main.py` docstring runtime line.
   Optionally note on the card that every entry-from-below is == 2 (mod 3), so
   U_j <= 2^j/12 + 1 for j >= 2 (unclaimed; a new claim if asserted).
6. **Dependency standing at filing.** If the live ledger has moved past
   2026-09-18T12:20:51Z, re-read L325 and L329 in `collatz/standing.md`;
   the tier-1 acceptance takes effect only while both stand at tier at
   least 1 with no stale mark.
7. No person, seat, session or harness name appears in the filed record.
