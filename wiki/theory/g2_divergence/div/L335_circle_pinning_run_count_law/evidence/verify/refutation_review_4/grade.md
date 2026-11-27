---
name: theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4/grade
title: 'L335 Grade: Whole-Claim Refutation Review'
desc: |
  Grade of the L335 refutation-charge review of the statement frozen at
  2026-11-11T00:28:46Z, by a fresh-context grader (Claude Opus 5.5) distinct
  from author, preparer, commissioner and reviewer: the filing, assignment
  and contract checks, reruns of the legs and the author evidence, the
  grader's own tests K1 to K6, rulings R1 to R5, and part (e) read as
  separate reports accepted together. Grade PASS, the tier-1 acceptance of
  clauses (a)-(f), the GUARD and the FENCES, with five conditions and one
  required correction; clause (g) not covered.
tags: []
sources: []
created: 2026-11-11T02:59:46Z
updated: 2026-11-11T02:59:46Z
---

# L335 Grade: Whole-Claim Refutation Review

## Grade

**PASS.** The review's verdict is **refutation-failed**, and this grade
confirms it.

The review is a whole-claim review under a refutation charge, and its report
meets the whole report contract. Under `docs/verification.md` ("Independence
and the assignment"), this PASS grade is therefore itself the **tier-1
acceptance of L335**. It covers the frozen statement only, with the scope and
the conditions below. The card records the tier, cites this grade, and asserts
no tier of its own.

**Reading of part (e).** The rule for separate reports accepted together
applies. The proof of L335 rests on four premise clauses: L329(a), L329(b)'s
no-11 clause, L329(c)'s Lemma T and L325(a). L325 and L329 each have a fresh
PASS grade on file, and each grade is that claim's tier-1 acceptance. Each
grade accepts exactly the statement text that L335 consumed
(`check_premise_texts.py`). The order is therefore:

1. L325 and L329 are graded first (done) and promoted first.
2. L335 is promoted after them.
3. The order is recorded on all three cards.

Section 8 explains why the live-row reading and the pinned-row reading do not
apply.

**Scope of the acceptance.**

- It covers clauses (a) to (f) with every consequence sentence, the GUARD and
  the FENCES.
- In (b), the sharpness sentence is accepted as what it says it is: a finite
  datum on its stated range. This grade reproduced the datum by a third route.
  The j = 2 sentence, p_2(m) = 3 for all m >= 2, is proved for every m and is
  accepted as proved.
- It does not cover clause (g), which labels itself "EXPLORATORY ... not
  theorem content". The parenthetical "mass mu_j forces non-hover dwells <= c
  log(1/mu_j) with c = (2/3)(1+o(1))" holds in a budget form that follows
  from (e). Read as a cap on each non-hover dwell with c = 2/3, it is false:
  x = 825 in B_9 is a witness (section 7, R2).

**Conditions at integration.** The integrator meets these before the card
records tier 1.

1. **Promotion order.** L325 and L329 are promoted to tier 1 first, each under
   its own grade with that grade's conditions met. L335 is promoted after
   them, and the order is recorded on the L325, L329 and L335 cards. If either
   premise does not stand at tier 1, with no stale mark, when L335 is promoted,
   this acceptance is not in force and L335 stays author-recorded.
2. **The acceptance binds the frozen statement.** The card may record tier 1
   under this grade only while its `statement:` field equals the frozen field.
   The default branch now carries a different L335 statement field. Its
   `_proof.md`, `evidence/` files and `tools/core` modules equal the reviewed
   bytes (`check_subject_drift.py`). The integrator lands the frozen statement
   in the same change that records the tier. Any other change to the statement
   field makes a new frozen subject, which this grade does not cover.
3. **The record resolves to the reviewed bytes.** The report names its subject
   by path and by the freeze time 2026-11-11T00:28:46Z. Unless the integrator
   confirms that the pinned revision was in the default branch's first-parent
   history at that time, the filed record names a preserved snapshot of the
   frozen subject under the claim's `evidence/assets/`. The snapshot omits the
   extraction manifest's revision and blob ids, which the identity rule does
   not allow. The record's index page states how the snapshot relates to the
   report.
4. **Standing text for (g).** The card's standing says that this acceptance
   does not cover (g). It also says that (g)'s parenthetical holds only in the
   budget form given in section 7, R2. The `statement:` field is not edited.
5. **Verifier quotations and earlier reviews.** The integrator makes the
   "Verifier quotations are claims" check, which this grade could not make,
   because the card's standing text is outside this grade's read set. The
   integrator compares the card's standing, and the evidence-page sentence
   that recounts an earlier review, with the filed reports, and corrects any
   sentence that misstates a ruling. Earlier reviews of L335 examined an
   earlier statement text. The card must not present them as reviews of the
   frozen text.

**Required correction (R1).** In `_proof.md` (f), Display 1, change
"(evidence check 7, exact rationals)" to "(evidence check 8, exact
rationals)". The change is confined to reviewed bytes outside the statement
field. Made exactly as written and disclosed on the card as the place where
the current text differs from the reviewed text, it leaves the acceptance in
force (`docs/verification.md`, "Grading and claim standing").

**Optional corrections.** Each is outside the statement field. Made exactly as
written and disclosed on the card, each leaves the acceptance in force.

- **R4.** In `_proof.md` (c), change "(evidence check 5, exact integers,
  j = 2..60, L = 2..40)" to "(evidence check 5, exact rationals, j = 2..60,
  L = 2..40)". In the docstring of `evidence/main.py`, change "Law-comparison
  grid, exact integers," to "Law-comparison grid, exact rationals,".
- **R3.** In `_proof.md` (c), after "(The boundary exception gamma has dwell
  1 < L and never enters the count.)", add: "If the Syracuse orbit of x never
  left B_j, dwell_j(x) is read as infinite; every count here uses only the
  events dwell_j(x) >= L, which say that x, ..., Syr^{L-1}(x) lie in B_j, so
  nothing changes."

## Grader

- **Role.** The grader: a fresh-context session (Claude Opus 5.5), given only
  this grading assignment.
- **Independence.** The grader is distinct from the author, the preparer, the
  commissioner and the reviewer. It took no part in writing L335, its proof,
  its evidence, the extraction, the assignment or the review. It had no
  contact with any of them beyond receiving this grading assignment.
- **Date of grading.** 2026-11-11 (UTC). The live ledger rows were read at
  2026-11-11T02:28:00Z.

## What was graded

- **The report.** `report.md` in the commissioning folder's `review/`, to be
  filed as
  `wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4/report.md`.
  Its legs `leg1_circle_complexity.py`, `leg2_block_census.py` and
  `leg3_counts_certificates.py`, with their recorded outputs, were graded with
  it.
- **Its subject.** These paths, as frozen at 2026-11-11T00:28:46Z and examined
  on 2026-11-11 (UTC), read through the preparer's extraction:
  - `wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index.md`
    (the `statement:` field);
  - `_proof.md`, `evidence/main.py` and `evidence/_index.md` (less its
    `verify/` link paragraph and its final sentence) in the same folder;
  - the `statement:` fields of
    `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md`,
    `wiki/theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index.md`,
    `wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index.md` and
    `wiki/theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index.md`;
  - the header and the L325, L327, L329 and L330 rows of `wiki/standing.md`;
  - `tools/core/harness.py`, `tools/core/maps.py` and `tools/core/dyadic.py`.
- **The contract.** `docs/verification.md` and `docs/anatomy.md` as they stood
  at the freeze.
- **The premise grades.** The PASS grades of L325 and L329 filed in this
  batch, read for their verdicts, scopes and conditions.

## Grader's read set

- **Read.**
  - The grading assignment and `assignment.md`.
  - Every file of `subject/`, and the two shim files under `run/`.
  - The whole review folder: `report.md`, the three legs and their outputs,
    `filing_note.md`, `reviewer_return.json` and the reviewer's scratch folder
    `tmp/`.
  - `docs/verification.md` and `docs/anatomy.md` at the pinned revision, by
    `git show`.
  - The live standing rows.
  - The `grade.md` files of L325 and L329, as the grading assignment directs.
- **Processed by program, not displayed.**
  - `check_assignment.py` reads, at the pinned revision, the five cards, the
    evidence page, `wiki/standing.md` (only the four premise rows are kept)
    and `docs/approach_vetting.md`. It prints booleans, counts and
    front-matter key names. From the withheld spans the grader learned only
    their sizes: 576 characters for the evidence page's link paragraph, and
    271 characters for its final sentence.
  - `check_premise_texts.py` reads the L325 and L329 statement fields in those
    two reviews' extractions and prints only booleans. It also reads the four
    premise statement fields on the default branch and prints the diffs of
    the L325 and L329 statement fields. That output is statement text only.
  - `check_subject_drift.py` reads the L335 files on the default branch and
    prints only booleans.
- **Displayed beyond the list above.** The import lines of the pinned
  `tools/__init__.py` and `tools/core/__init__.py`, which are code only. A
  scratch probe also displayed the subject-side text around the evidence-page
  cuts, and a diff of one `docs/approach_vetting.md` paragraph against its
  quotation.
- **Not read.** Earlier reviews or grades of L335, including the earlier grade
  folder beside this one: only its name was seen, in a directory listing. Also
  not read: the card's standing text and any other card body text, `prep/`,
  any other review's report, and the web.
- **Other repository contact.** `git fetch -q` and `git show` reads.
  There was one deviation: a single `git log -1` of the default branch. It
  printed the head commit's id, its date and its merge subject line, and no
  file content. Nothing in any checkout was edited, staged, checked out or
  switched. All writes are inside this `grade/` folder, and every run used
  nice 10.
- **Exposure.**
  - The first live standing lookup had L335 added to its pattern by mistake.
    It printed L335's default-branch ledger row: proved, tier 1. That row
    describes the statement text the default branch carries, which differs
    from the frozen one. Ruling: immaterial. The row carries no review
    content, and nothing in this grade follows from it. Condition 2 rests on
    `check_subject_drift.py`, which shows the drift directly.
  - The session context carried the organization-wide agent instruction file,
    which holds coding and writing conventions and no claim content. Ruling:
    immaterial.
  - The earlier grade folder's name says that an earlier grade was void
    because the report was missing. The folder was not opened. Its name
    concerns filing, which section 1 checks independently. Ruling: immaterial.

## 1. Filing of report.md

`check_filing.py` shows the following:

- `report.md` is byte-identical, at 33,865 bytes, to the text between the
  BEGIN and END marker lines in the `problems` field of `reviewer_return.json`.
  Each marker occurs once, and nothing follows the END marker. The returned
  text already ends with the line break before the END line, so the filing
  note's "adding only a final newline" makes no difference to the bytes.
- The return's `verdict` field and the report's Verdict section both say
  refutation-failed, in full.
- Every file the return lists exists.
- Neither the report nor the legs carry a commit, blob or digest string.

The return's `summary` field and its three PROBLEM paragraphs agree with the
report and add nothing to it.

**Ruling: the filing does not affect the record's validity.** Every word of the
report is the reviewer's. The commissioner acted only as a clerk, after the
verdict, and added no content. `filing_note.md` discloses the route. The
report whose absence voided the earlier grade is now present, and its text is
verified.

## 2. The assignment

- **Items.** Items 1 to 6 of the list in `docs/verification.md` are present.
  Item 7 does not apply. The review covers one claim. It is also not a second
  cycle of an earlier subject, because the pinned revision changed the
  statement field, which makes the frozen text a new subject.
- **The exact subject** (`check_assignment.py`):
  - `subject/` holds exactly the manifest's files (X1).
  - The five whole files equal the pinned bytes and the manifest's blob ids
    (X2).
  - Each of the five card excerpts equals the whole `statement:` field of its
    pinned card (X3). The field is followed by the `status` key in every card.
  - The evidence page is the pinned page less exactly two cuts, with no
    insertion: the `verify/` link paragraph, and the final sentence (X4).
  - The standing excerpt equals the pinned header and the four premise rows
    (X5).
  - Every subject file still has the identity the reviewer recorded when its
    review started (X6).
- **The quoted contract** (X7, X8). All nine quoted blocks are verbatim in
  their named documents at the pinned revision. Two small points are
  immaterial:
  - The verdict-words block joins two paragraphs of "Grading and claim
    standing" that are not adjacent, and it does not mark the gap. The two
    paragraphs between them concern stale standing and refutation
    certificates, and the review needed neither.
  - The `docs/approach_vetting.md` block ends with the one sentence its header
    announces. The sentence is verbatim apart from its line breaks.

  The quotations of items 1, 2 and 6 are verbatim.

- **The ledger list is complete** (X10). The L335 files cite L325, L327, L329
  and L330, besides L335 itself. The token "L3" in the GUARD is not a citation
  of a ledger row. No consumed row is omitted. The reviewer disclosed two
  consumption sites that the list does not name:
  - `_proof.md` (f) uses L327(b)'s capacity figure without citing it;
  - `_proof.md` (f) uses L325(a) without citing it at that spot.

  Both rows are listed, and neither site adds a premise beyond those section 8
  treats. Ruling: immaterial.

- **Exclusions.** The subject carries no author plans, advocacy or sibling
  verdicts. The assignment states four process facts:
  - the pinned commit changed the statement field;
  - reviews of L325 and L329 were under way, with no grade filed;
  - the default branch's rows for L325 and L329 differed from the subject's
    rows;
  - the durable home's name, `refutation_review_4`.

  None of them carries a verdict or any mathematics. Content test: nothing in
  the report could only have come from them, and the report's attacks do not
  follow them. Ruling: immaterial.

## 3. The report contract

| Contract part | Present | Grader's assessment |
| --- | --- | --- |
| Subject block | Yes | It gives the role and independence facts, the model, every subject path with the freeze time, the examination date, the scope and convention, and the code locations with rerun lines. It quotes no commit, blob or hash. |
| Independence section | Yes | It covers separation, the material allowed and actually read, that the subject stayed unchanged (X6 confirms this), repository access, and exposure (none; the instruction file is disclosed). It records facts, not a transcript. |
| (a) Restatement | Yes | Faithful. It keeps every quantifier ("for every j >= 2 and L >= 2", "2 <= L_0 < L*(j)"), the convention, the divergent-orbit and cap hypotheses of (f), the finite status of the sharpness datum, and the non-theorem status of (g). It says "(a)-(e)" where the statement says "(a)-(f)" for all-integer claims; it then treats (f) correctly as an orbit criterion. Immaterial. |
| (b) Checklist verdicts | Yes | All 7 canonical modes, the Collatz-specific item and all 12 named patterns have verdict lines, with the inapplicable ones marked. Both neighboring disciplines are reported. |
| (c) Weakest steps | Yes | Three steps, re-derived in the reviewer's own words: the cut set with right-continuity, the passage from real arcs to integers, and the law comparison for all j. |
| (d) Strongest attack | Yes | The four failure routes of the arc-to-integer conversion, why each failed, and the two defects outside theorem content with their witnesses. |
| (e) Dependencies | Yes | It assigns a role to every consumed row and confirms that the definitional setting is well-defined. It reports three readings with the live read time (2026-11-11T01:29:39Z) and the rows as read, and leaves the reconciliation to the grader, as the assignment asks. |
| Verdict | Yes | **refutation-failed**, in full, in the report and in the return. |
| Independent code | Yes | Three self-contained legs filed in `review/`, none of them scratch-only. They use the standard library and exact arithmetic on every verdict path, exit nonzero on failure, name their subject and date, and carry rerun lines that work from the filed folder. |

## 4. Independence record of the review

The record qualifies.

- The reviewer worked in fresh context. It had no contact with the author, the
  preparer, the grader or any other reviewer before filing.
- It read the allowed set. Its only repository access was the section 6
  lookup, plus `git hash-object` on subject files.
- The file times agree with the report, all on 2026-11-11 (UTC):
  - the extraction was written at 01:06Z and the assignment at 01:12Z;
  - the live rows were read at 01:29:39Z;
  - the legs and their outputs were written between 01:31Z and 01:32Z;
  - the last scratch probe was written at 01:36Z;
  - the report was filed at 01:58Z.
- The subject is unchanged: X2 to X6.
- No excluded content reached the reviewer, so no materiality ruling is
  needed beyond those in section 2.

## 5. Reruns (`rerun_reviewer.py`)

- **The reviewer's legs.**
  - In full mode, each leg exits 0 with ALL CHECKS PASS and prints exactly its
    filed output. Leg 1 takes 1.3 s, leg 2 28.5 s and leg 3 10.1 s, under
    Python 3.13.
  - In `--quick` mode, legs 1 and 2 also pass.
- **The subject program.** `evidence/main.py` was run through the assignment's
  substitute command, with the shim from the commission folder. It exits 0
  with "ALL CHECKS PASS (20 checks)" in both `--quick` and full modes, in
  0.15 s and 0.16 s. The two modes print the same 20 checks, apart from the
  ranges named in them. This confirms the report's figure of 20 checks, the
  docstring's runtimes, and the evidence page's "both modes cover every check".
- **The verbatim rerun line.** It was not run, because it needs the
  repository checkout. A static check of the pinned package is consistent with
  the preparer's import-identity statement:
  - `tools/__init__.py` star-imports `tools.core`;
  - `tools/core/__init__.py` star-imports `harness` and `maps`;
  - their `__all__` lists export `Checker`, `evidence_parser` and `syr_step`.

  Only the `uv` wrapper and the import of the rest of the package are
  unexercised. The integrator runs the verbatim line once on the landed text.

## 6. The grader's own tests

**Weakest step 1: the cut set and right-continuity in (b).** I re-derived it.

- f maps [2^j, 2^{j+1}) into itself by (a)(i), so f^k is a total real map.
- Let A = [c, d) be an arc between consecutive points of S_m. Induction on
  k < m shows that f^k(A) is a half-open interval inside one letter cell:
  - Suppose f^k(A) is a half-open interval inside one cell. Then f is affine
    and increasing on it, so f^{k+1}(A) is again a half-open interval, inside
    B_j.
  - If gamma_j lay strictly inside f^{k+1}(A), some interior point of A would
    lie in f^{-(k+1)}(gamma_j), which is a subset of S_m.
- So the word is constant on A, its left endpoint included. That is the
  right-continuity claim, and it gives p_j(m) <= |S_m|.
- Injectivity makes each f^{-k}(gamma_j) empty or a single point.
  f^{-1}(seam) = {gamma_j}, because the low branch would need
  (2^{j+1} - 1)/3 < 2^j. So |S_m| <= m + 1.
- Each word's realizer set is an interval, being an intersection of affine
  pullbacks of intervals. So distinct arcs carry distinct words exactly when
  adjacent arcs differ.

**Weakest step 2: from arcs to integers in (c).** I re-derived it.

- Let x be odd in B_j with dwell_j(x) >= L, and consider each of its first L-1
  steps. If the step has v = 1, the point is below gamma_j. If v = 2, the
  point is at or above gamma_j, and not equal to it, since gamma_j has
  valuation j + 2. v >= 3 is impossible, because (3x+1)/8 < 2^j.
- So x follows f, and its intrinsic word is the word of its arc.
- The word fixes the T-parity string 1 0^{v_0-1} ... 1 0^{v_{L-2}-1} of length
  E_w. By Lemma T, the word's realizers lie in one class mod 2^{E_w}.
- E_w >= E_min(L), because after a 1 the next point exceeds gamma_j.
- A class mod 2^E meets a half-open interval of length l in fewer than
  l/2^E + 1 points. Summing over at most L arcs of total length 2^j gives the
  law.

The argument is in fact exact. Write c_w for the word's affine offset, so that
x_{L-1} = (3^{L-1} x + c_w)/2^{E_w}; it starts at c = 0 and each letter v
updates it to 3c + 2^e, where e is the sum of the earlier letters. Within an
arc A with word w, an integer x has dwell_j(x) >= L if and only if
3^{L-1} x + c_w == 2^{E_w} (mod 2^{E_w + 1}). That is a single class mod
2^{E_w + 1}; the extra bit records that the last point is odd. Leg K1 below
uses this to count N_j(L) exactly at any j.

**Weakest step 3: the comparison in (c), for all j.** I re-derived it.

- Write t = 2^{j-E_min(L)}. The new law is t + L, and the old law is
  W max(1, 2t), with W = W(L-1).
- If t >= 1/2, then old - new = t(2W - 1) - L >= W - L - 1/2. If t < 1/2,
  then old - new = W - t - L > W - L - 1/2.
- W(5) = 7, and W(m+1) - W(m) = W(m-4) >= 2 for m >= 5. So W(L-1) >= L + 1
  for every L >= 6, and the new law is strictly smaller there.
- For L = 2 to 5, W(L-1) = L. The old law is smaller exactly while 2t <= 1,
  except at L = 2, where t >= 2 always. This gives the seven named points,
  each with E_min(L) >= j + 1.

**Computational legs** (`grade_legs.py`, all 19 checks pass). The predictions
were written into the program before its first run.

- **K1, a fourth exact route for (c), (d) and (e).** N_j(L) is computed as one
  residue class per arc, as in step 2. It differs from the subject's
  per-point iteration and from the reviewer's successor table.
  - K1a: it equals brute-force forward counts for every j <= 20 and every
    L >= 2.
  - For j = 2..160 and every L, it confirms:
    - K1b: the law (c);
    - K1c: H_j <= L*(j), and no dwell reaches L*(j) + 1;
    - K1d: the exact block-mass bound of (e) at every 2 <= L_0 < L*(j);
    - K1e: right-continuity at every arc's left endpoint.
  - Data, finite only:
    - there are no hover starts for j <= 160;
    - the worst ratio to the (c) bound is 0.4444, and to the (e) bound
      0.4188;
    - L*(j) minus the largest dwell is 1, 4, 5, 6 and 9 at j = 20, 40, 80,
      120 and 160.
- **K2, a third route for p_j(m).** Words are extended at the front by
  inverse branches: I_{a.w} = cell_a meet g_a(I_w). For j = 2..40 and
  m <= 60:
  - p_j(m) <= m + 1, and p_j(m) is nondecreasing in m;
  - the sharpness datum and p_2(m) = 3 are reproduced;
  - equality first fails at exactly (2, 3), (3, 51) and (5, 47), and at no
    other j up to m = 60. This is the reviewer's datum. The finite-range hedge
    is therefore needed, and it is in place.
- **K3.** The seven-point set is exact for all j, by the case split of step 3.
  W(L-1) >= L + 1 holds for every L >= 6.
- **K4, the (g) witness.**
  - The run 825 -> 619 -> 929 -> 697 -> 523 -> 785 -> 589 lies in B_9, with
    letters 2,1,2,2,1,2.
  - It exits by v = 3 to 221. Its dwell is 7, which is below L*(9) = 8, so
    the run is not a hover run.
  - (2/3) log2(512/7) < 4.2, in the integer form 512^10 < 2^63 · 7^10.
- **K5, the certificates.**
  - The tail closed forms equal exact partial sums plus exact geometric
    remainders.
  - The four delta' displays are exact, and Q_j(L_0) <= L_0^2 + L*(j)^2/2.
  - The 13/12 certificate holds by the subject's own route: the partial sum
    is 0.352892, and with the 1/301 tail it is 0.356214.
  - The true sum is below 0.355116, by the tail (2/3)/301 + (5/3)/(2 · 301^2).
  - One sub-check of K5 was restated after the first run. As first written,
    it compared the subject's 1/301 tail with 0.3552, which that tail cannot
    reach. That was the grader's own error, not a finding about the claim, and
    the program's docstring records it.
- **K6, mutations of the reviewer's legs.** Each mutation had its outcome
  stated in advance, and all eight behaved as predicted.

  | Mutation | Predicted outcome | Result |
  | --- | --- | --- |
  | M1, leg 1: sharpness range widened to m <= 55 | fails | only C1 fails |
  | M2, leg 1: gamma_j moved | fails | check A and the checks built on it fail |
  | M3, leg 2: residue modulus 2^{E+1} | passes | passes; the extra bit is a true fact |
  | M4, leg 2: residue modulus 2^{E+2} | fails | only check 4 fails |
  | M5, leg 2: the law (c) without its "+ L" term | passes | passes |
  | M6, leg 3: seven-point set without (5, 5) | fails | only check 3 fails |
  | M7, leg 3: 13/12 replaced by 3551/10000 | fails | only check 7 fails |
  | M8, leg 3: 13/12 replaced by 356/1000 | passes | passes |

  M5 shows that the censuses never use the "+ L" term. The law's check can
  fail there only through its main term, as the reviewer's control NC2 shows.
  This is a coverage fact, not a defect: the "+ L" term is the proof's
  allowance for the number of arcs, and the proof covers it. None of the
  verdict's legs is decoration.

No counterexample, invalid step, unproved load-bearing step or canonical
failure mode was found in the frozen statement's theorem content or in its
proof.

## 7. Rulings on the reviewer's findings

- **R1: the evidence pointer in `_proof.md` (f). Confirmed.** In
  `evidence/main.py`, the docstring's item 7 and code section 7 are the
  suppression checks of (e). The 13/12 certificate is item and section 8. The
  pointer is a refuted reproducibility note. The certificate itself exists,
  passes, and is confirmed by leg 3 and by K5. This is handled by the required
  correction.
- **R2: the forcing parenthetical in (g). Confirmed. It is not a refutation of
  the statement.**
  - The witness reproduces exactly (K4).
  - (g) declares itself non-theorem content, and it leaves mu_j and the
    variable of o(1) undefined.
  - Under the asymptotic reading, finite data cannot refute the sentence. The
    census agrees with that reading: L*(j) minus the largest dwell grows only
    slowly (K1).
  - The supported content is this budget form. If the block-j odd-point mass
    at dwell >= L_0 below L*(j) is at least mu_j, then by (e)
    mu_j <= delta'(L_0) + Q_j(L_0) 2^{-j}. So once mu_j is well above
    Q_j(L_0) 2^{-j}, L_0 <= (2/3)(1 + o(1)) log2(1/mu_j) as mu_j -> 0.

  This is handled by the scope of the acceptance and condition 4.

- **R3: dwell_j on a hypothetical in-block cycle. Confirmed as a definitional
  edge, with no effect.** Whether dwell is read as infinite or as the cycle
  length, (c) to (e) bound only the sets {x : x, ..., Syr^{L-1}(x) lie in
  B_j}, which are well defined. (f) concerns divergent orbits. The optional
  correction states the convention.
- **R4: "exact integers" for the comparison grid. Confirmed.** The grid
  compares exact Fractions. The optional correction fixes the wording.
- **R5: the census data.** The data are reproduced by the reruns and by K1.
  They are finite data only.
- **The three weak checks of `evidence/main.py`. Confirmed by reading.**
  - "widening chain" compares constants only.
  - "H_j <= L*(j) on census" cannot fail on its range, where H_j = 0.
  - "partial sums below the exact closed form" holds for any positive series.

  No clause rests on these checks, so no action is required.

## 8. Dependencies (part (e))

**The rows as read.** The live rows on the default branch, read at
2026-11-11T02:28:00Z with the assignment's lookup:

```text
| L325 | [divclose equivalence package](theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md) | g2_divergence | proved | 1 | `Collatz.L325.claim` |
| L327 | [occupancy criterion capacity](theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index.md) | g2_divergence | proved | 0 |  |
| L329 | [inblock dwell rigidity](theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index.md) | g2_divergence | proved | 1 |  |
| L330 | [entry crossing run ledger](theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index.md) | g2_divergence | proved | 1 |  |
```

These rows are the same as the reviewer's reading at 01:29:39Z. No row is
stale. The pinned-revision rows give L325 and L329 at tier 0, and L327 and
L330 as above.

**A discrepancy, resolved.** The grading assignment says that L325 and L329
"stand at tier 0 on the default branch until the integration". The live
rows say tier 1. `check_premise_texts.py` reconciles the two:

- The live tier-1 rows describe the statement texts the default branch still
  carries.
- Those texts differ from the texts L335 consumed: in L325(e), the base-time
  wording, and in L329(f), the rotation-coding wording.
- The consumed texts are the repaired ones. They are tier 0 at the pinned
  revision, and they take tier 1 only from their fresh grades.

The assignment's sentence is true of the consumed texts.

**Premises by role.** I agree with the reviewer.

- **Load-bearing:**
  - L329(a), the letter dichotomy, in (a)(iv) and through it in (c) to (f);
  - L329(b)'s no-11 clause, in (c);
  - L329(c)'s Lemma T, in (c) to (f);
  - L325(a), which says that divergent orbits have pairwise distinct values.
    It is needed for the orbit corollary of (c) and for (f).

  L325(a) is elementary, and both the reviewer and this grade re-derive it.
  But the proof cites it as a premise, and part (e) applies to the citation as
  written.

- **One consequence sentence:** L329(c)'s count law, for "Both stand".
- **Definitional:** L329's setting. It is well-defined without any asserted
  L329 result.
- **Comparison, fence or terminology only:**
  - L329(c)'s bound W(m) <= 2(4/3)^m, L329(d) and L329(e);
  - L327(b) and L327(c);
  - L325(c)(5);
  - L330(e). Its "which remains true" also follows from L335(f) itself,
    because L*(j) <= (2/3)(j+1) + 5/3 < 6 · 2^{(7/25)(j+1)} for every j.

Every load-bearing clause reads the same in the default-branch text and in the
consumed text. Each lies inside its premise grade's scope:

- The L325 acceptance covers clause (a) without qualification. Its T-clock
  reading concerns only (e).
- The L329 acceptance covers the frozen statement. The readings recorded in
  its section 8 concern (d), (f) and the GUARD, none of which L335 consumes.

**The three readings.**

- **Live rows.** Read literally, (e) passes, because L325, L329 and L330 stand
  at tier 1 with no stale mark. This grade does not rely on that reading, for
  three reasons:
  - The tier-1 rows certify the older default-branch texts.
  - The integration that lands L335's frozen statement replaces those texts
    with the repaired ones, whose tier comes only from the fresh grades.
  - The L329 grade found the older clause (f) wording false on its natural
    reading.
- **Pinned-revision rows.** (e) fails, because the load-bearing L325 and L329
  rows are tier 0.
- **Separate reports accepted together.** This is the reading that applies.
  The cited claims are graded first: both PASS grades were filed before this
  one, and each covers exactly the consumed text. The cited claims are then
  promoted first, and the order is recorded on all three cards. With that
  order, (e) is met when L335 is promoted. Condition 1 binds it. L327 is tier
  0 in every reading, but it is not load-bearing. L330 is tier 1 in every
  reading.

## 9. Filing hygiene for the integrator

None of these items affects validity. List each edit made at filing on the
record's index page.

- File `report.md` and the three legs. Their recorded outputs may travel as
  reference. They carry no evidentiary weight (`docs/anatomy.md`,
  "Evidence"), and this grade reproduced all three byte for byte.
- Do not file `reviewer_return.json`. It is a returned message, it names
  absolute workspace paths, and its report text duplicates `report.md`. The
  durable record excludes message transcripts. `check_filing.py` then becomes
  historical, dated 2026-11-11.
- Do not file `review/tmp/` (assignment section 5).
- Reduce `filing_note.md` to role wording ("the commissioner", "the
  environment"), without the quoted tool refusal. Alternatively, state the
  route in one sentence on the record's index page: the commissioner filed the
  report verbatim from the reviewer's returned text, and this grade verified
  byte identity.

## Grade files

Each program uses only the Python standard library, exits nonzero on failure
(`check_subject_drift.py` reports data and fails only if it cannot read a
file), and has its output beside it as `<name>.output.txt`. The revision is an
argument, so no commit id is written into these files. Run each from this
folder at nice 10. Below, `<clone>` is a repository clone, `<rev>` is the
pinned revision named in the assignment, and `..` is the commissioning folder.

- `check_filing.py`: the filing of `report.md`. Takes under 1 s.
  `python3 -I -B check_filing.py ../review`
- `check_assignment.py`: extraction fidelity, the quoted contract text, and
  the ledger list. Takes about 2 s.
  `python3 -I -B check_assignment.py <clone> <rev> ..`
- `check_premise_texts.py`: the premise texts consumed, accepted and live. It
  reads the default branch, so its result is dated: run at
  2026-11-11T02:35:43Z.
  `python3 -I -B check_premise_texts.py <clone> ../..`
- `check_subject_drift.py`: L335's reviewed bytes against the default branch.
  Dated: run at 2026-11-11T02:36:44Z.
  `python3 -I -B check_subject_drift.py <clone> <rev> ..`
- `rerun_reviewer.py`: the reviewer's legs and the subject program. Takes
  about 45 s. `python3 -I -B rerun_reviewer.py ..`
- `grade_legs.py`: the grader's tests K1 to K6. Takes about 45 s, and writes
  its mutants under `tmp/mutants/`. `python3 -I -B grade_legs.py ../review`
- `tmp/`: scratch probes and mutant copies. Not part of this grade.
