---
name: theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review_2/grade
title: L63 grade, second cycle
desc: |
  Grade of the second L63 refutation-charge review by a separately spawned
  fresh-context grader (Claude Opus 5.5): filed report confirmed verbatim,
  assignment, contract and independence checked, author evidence and the
  reviewer's check.py rerun, a grader spot leg added, load-bearing steps
  re-derived; grade PASS on verdict refutation-failed, tier 1 asserted for
  the statement as frozen on 2026-10-07.
tags: []
sources: []
created: 2026-10-07T21:43:38Z
updated: 2026-10-07T21:43:38Z
---

# L63 grade, second cycle

***

- **Grader:** separately spawned fresh-context session, Claude Opus 5.5; not
  the author of L63, not a collaborator on it, not the reviewer, and not a
  grader of the earlier cycle; given only this grading assignment.
- **Report graded:**
  `wiki/theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review_2/report.md`
  (front matter dated 2026-10-07T21:28:13Z), with the reviewer's retained leg
  `check.py` and its reading copy `output.txt` in the same folder.
- **Filing facts:** the tool harness of the review did not let the reviewer
  write report files, so the reviewer returned the report's full text as its
  assignment asked, and the commissioner filed that text as `report.md` on
  2026-10-07 at 21:38Z, before this grade. I compared the filed file with the
  returned text, which the commissioner keeps outside the repository: the two
  are byte-identical (21,916 bytes each, same final newline). The reviewer
  wrote `check.py` (21:30Z) and `output.txt` (21:30Z) in this folder itself.
- **Subject:** L63 as frozen on 2026-10-07: the `statement:` field of
  `wiki/theory/wall/drift/L63_quantified_drift_floor/_index.md` with its
  Conventions and Scope paragraphs,
  `wiki/theory/wall/drift/L63_quantified_drift_floor/_proof.md`, and the
  evidence program
  `wiki/theory/wall/drift/L63_quantified_drift_floor/evidence/main.py`
  (`evidence/_index.md` and `evidence/verify/` excluded); premises consumed:
  none; library sources: none. It was carried in the commissioner's
  extraction `tmp/review_L63/subject.md` (ignored scratch, not a durable
  citation), written at 21:21Z, after the card's last change at 21:09Z and
  the proof's and program's at 21:03Z.
- **Review kind:** refutation-charge whole-claim review seeking tier 1, a
  fresh blind cycle on the statement repaired on 2026-10-07. No Lean
  declaration exists for L63, so tier 2 is not in question.

## Grade: PASS

## Tier asserted: 1

For the statement of L63 as frozen on 2026-10-07: clauses (i) to (v) of the
`statement:` field, for the charter map C with the 3n - 1 mirror in (v),
with its Conventions and Scope paragraphs. The reviewer's verdict is
**refutation-failed**. The report meets every part of the contract in
`docs/verification.md` "Report contract — void if any part is missing", its
independence record holds, and no premise is consumed, so part (e) is met at
filing. The two findings lie outside the statement field and the proof and
do not bear on the verdict.

## 1. Ruling on the verbatim filing

A report written during the blind cycle and filed verbatim by the
commissioner meets the contract. The contract governs what the report
contains and records, not who performs the file write.

- **The text is the reviewer's.** The filed bytes equal the returned text
  exactly; the commissioner added and changed nothing. Copying the text into
  the durable home is a clerical act that contributes no review content.
- **The text was fixed before any grade.** The report is dated 21:28:13Z and
  was filed at 21:38Z; this grade is the first of the cycle and was written
  after both. The report mentions no grade and no grader file.
- **The report says how it was produced.** Its independence section states
  that the reviewer wrote only `check.py` and `output.txt` in this folder and
  a draft of the report outside the repository, which matches the folder's
  contents and timestamps.

## 2. Assignment check against the exclusions

- **Item 1, refutation charge:** present.
- **Item 2, statement, convention and premises:** the whole `statement:`
  field with its in-statement convention (the map line and the 3n - 1 mirror
  of (v)); the premise list "none". Re-derived from the frozen bytes, I agree
  the list is complete: the proof names L44 for M_p = 6^{D_p}, L29 for "a
  value repeat makes the orbit eventually periodic", L31 as the liminf edge
  it derives, and L10 as an unused sharpening. M_p = 6^{D_p} is part of the
  statement's own definitions and follows in one line from 6^alpha = 2
  (6^{k - alpha p} = 6^k / 2^p = 3^k / 2^{p - k}), so it is definitional
  material well defined without L44 (tier 0); the L29 fact is immediate for a
  deterministic map; L31 is a target and L10 is not used. The classical bound
  H_m <= 1 + log m is not a ledger row, and the reviewer supplied a route
  that avoids it ((c) item 1), which I checked (section 4).
- **Item 3, exact subject:** paths and freeze date given; the extraction
  follows the cut in `docs/verification.md` "Independence and the
  assignment" item 3. I compared it with the tree: its statement field equals
  the card's `statement:` field line for line, its Conventions and Scope
  paragraphs equal the card's, and its proof section equals `_proof.md` apart
  from one trailing blank line. It carries none of the card's Standing,
  Status, History or Roadmap text, its tier, the evidence index, or any
  earlier review. The evidence index is excluded whole, a stricter cut than
  the rule requires, which removes nothing the review needs.
- **Items 4 to 7:** the whole of `docs/verification.md` and `docs/anatomy.md`
  "Tiers"; the durable home; the dependency check at filing; a single claim
  in a fresh blind cycle on a repaired statement. Because the statement
  changed on 2026-10-07, `docs/verification.md` "Grading and claim standing"
  makes it a new frozen subject that takes a tier only from a fresh blind
  review, so no prior-cycle attacks were owed and none was supplied. No
  batch reproduction leg applies.

I found no excluded material in the assignment.

## 3. Contract and independence check

| Contract part | Present | Note |
| --- | --- | --- |
| Subject block | Yes | Reviewer role and model, frozen paths and date, scope and convention, code path and rerun line |
| Independence section | Yes | Separation, material read and not read, subject unchanged, exposure |
| (a) Restatement | Yes | All five clauses with quantifiers, the per-window hypothesis and both readings of "such an orbit" |
| (b) Checklist verdicts | Yes | All 7 canonical modes, all 12 named patterns, the 2-adic item, the two neighbouring disciplines |
| (c) Weakest steps | Yes | Three, in the reviewer's words; the log cap by a different route |
| (d) Strongest attack | Yes | The cap, its sharpness language, and the mirror floor |
| (e) Dependencies | Yes | None consumed; reading of `wiki/standing.md` on 2026-10-07 recorded |
| Verdict in full | Yes | refutation-failed |

- **Independence.** The reviewer read the extraction, `_proof.md`,
  `evidence/main.py`, the two docs, `tools/core/maps.py` (the map definition
  the statement names) and the header and the L10, L29, L31 and L44 rows of
  `wiki/standing.md`. None of these is excluded: the standing rows carry
  only id, name, area, status and tier, and are what part (e) needs. The
  reviewer did not open the card file, the evidence index, the earlier
  record or any grade.
- **Exposure ruling.** A directory listing showed the reviewer the names
  `_index.md` and `refutation_review` in `evidence/verify/`; neither was
  opened. By the content test, nothing in the report could only have come
  from two file names, and neither the direction of an attack nor the
  strength of the charge follows from them. I rule the exposure immaterial.
- **Reported standings.** I checked the four rows on 2026-10-07: L10, L29 and
  L31 proved at tier 1, L44 proved at tier 0, as the report says.
- **Reproducibility notes in the report.** `evidence/main.py` gives 41
  checks in full mode (1.24 s here) and 30 in quick mode (0.09 s), as the
  report states. `check.py` takes 7.4 s here (the report says about 8 s, its
  docstring about 10 s; immaterial).
- **One coverage note on `check.py`.** Its rides stop three steps after the
  first visit to 1, so the odd value 1 enters at most once and every ride's
  odd values are pairwise distinct. Leg B's "maximal distinct window" is
  therefore always the whole ride, which is why legs A and B count the same
  1,914,634 cuts. The label is accurate (every window checked is distinct),
  and the repeated-value case is covered by the failing controls of leg G.
  Not a defect.

## 4. Reruns and re-derivations

All runs from the worktree root on 2026-10-07, each exit 0.

- **Author evidence.** `uv run --no-sync python
  wiki/theory/wall/drift/L63_quantified_drift_floor/evidence/main.py`:
  `ALL CHECKS PASS (41 checks)`; with `--quick`: `ALL CHECKS PASS (30
  checks)`.
- **Reviewer leg.** `uv run --no-sync python
  wiki/theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review_2/check.py`:
  `ALL LEGS PASS`; its output equals `output.txt` byte for byte. With
  `--quick`: `ALL LEGS PASS`.
- **Grader leg.** `python3
  wiki/theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review_2/grader_spot.py` (this
  folder; stdlib only, nothing imported from the author's program, the
  reviewer's leg or the corpus tools): `ALL SPOT LEGS PASS` in 2.1 s.
  - S1, the headline constant in exact integers: C(k)^6 <= 20 k for every
    k <= 3000, with 20 < e^3. The leg fails for a constant 5, since
    C(1)^6 = 4096/729 > 5.
  - S2, the k_p = 2 extremum over all orbits by a primitive with no rides: a
    window with two odd steps has odd values a (the odd part of n_0) and b
    (the odd part of 3a + 1). Over every odd a <= 10^6 with a != b the
    maximum of P is 64/45, at (a, b) = (5, 1), below C(2) = 40/27; for
    a >= 7 the bound (22/21)(4/3) = 88/63 < 64/45 covers every a. This
    proves the reviewer's k_p = 2 fact for all orbits, not only for
    n_0 <= 20000.
  - S3, long rides from n_0 = 2^j - 1 for j <= 160 to the first 1 (175,328
    cuts, k_p up to 721): the cap in integer form at every odd-step cut and
    the certificate 20 k 3^{6k} n_0^6 >= 2^{6e} at every cut with k >= 1.

Re-derived by hand from the extraction:

- **(i).** An odd step is n_{j+1} = 3 n_j (1 + 1/(3 n_j)) and an even step
  halves; the product of the p step identities is
  n_p = n_0 3^{k_p} 2^{-e_p} P_p, exact over the rationals, with e_p = p -
  k_p. With n_p >= 1 this gives M_p >= 1/(n_0 P_p), and taking log base 6
  with M_p = 6^{D_p} gives D_p >= -(log n_0 + E_p)/log 6. E_p >= 0 since each
  factor exceeds 1.
- **(ii).** k distinct odd positives sorted increasingly satisfy
  m_i >= 2i - 1, and m -> 1 + 1/(3m) decreases, so P_p <= C(k_p). Using
  log(1 + x) <= x, E_p <= S_k / 3 with S_k the sum of 1/(2i - 1), i <= k. For
  i >= 2 and x in [i - 1, i], 1/(2x - 1) >= 1/(2i - 1), so S_k <= 1 +
  (1/2) log(2k - 1) and E_p <= 1/3 + (1/6) log 2 + (1/6) log k
  < 0.45 + (1/6) log k. This is the reviewer's route and it does not need
  H_m <= 1 + log m. The proof's own route (S_a <= 1 + H_{a-1}/2 termwise, then
  the classical bound) is also correct.
- **(iii) and (iv).** Insert (ii) into (i). For k_p >= 1 and p >= 2, with
  k_p <= p, k_p/p >= alpha - (log n_0 + 1/2 + (1/6) log p)/(p log 6), which
  is alpha - O(log p / p) with an n_0-dependent constant; at p = 1 with
  k_1 = 1 the bound holds since 1 > alpha. At k_p = 0, P_p = 1. A divergent
  orbit is unbounded, so it repeats no value, so every window qualifies and
  D_p >= -(log n_0 + 1/2 + (1/6) log p)/log 6 at every p; a word with
  D_p <= -c p (c > 0) at infinitely many p contradicts this. For (100)^inf,
  D_{3m} = m(1 - 3 alpha) and 1 - 3 alpha < 0 iff 8 > 6. For realizers: if
  n = 1 + 2^s t with s >= 3, then (3n + 1)/4 = 1 + 3 * 2^{s-2} t, so
  n_0 = 1 + 2^{2m+1} follows (100)^m; for 2^25 + 1 the value after 12 blocks
  is 1 + 2 * 3^12 = 1,062,883, odd, then 3,188,650 (even), then 1,594,325,
  odd where the word wants even, so it leaves the word at step 38, matching
  leg E.
- **(v).** Under 3n - 1 each odd-step factor 1 - 1/(3 n_j) lies in
  [2/3, 1), so 0 < P_p^- <= 1 with equality iff k_p = 0; then
  M_p = n_p/(n_0 P_p^-) >= 1/(n_0 P_p^-) >= 1/n_0, the second strict once
  k_p >= 1, and the orbit 8, 4, 2, 1 gives M_3 = 1/8. The +1 system does dip:
  the orbit of 3 at p = 7 has n_7 = 1, k_7 = 2, e_7 = 5 and
  M_7 = 9/32 < 1/3, with P_7 = 32/27, and the dip in log scale is at most
  E_p, bounded by (ii) on distinct windows.
- **Equality set of the cap.** Equality P_p = C(k_p) needs the odd values
  {1, 3, ..., 2k - 1}. For k >= 2 the set contains 3, whose only C-preimages
  are even, so the window starts at 3 * 2^s and its odd values are 3, 5, 1,
  then 1 again. So equality holds only at k_p in {1, 3}, as the reviewer
  found (S2 confirms the orbit of 3's odd values).

I found no defect in the statement or the proof.

## 5. Findings

I accept both findings as minor and non-blocking; neither touches the
`statement:` field or `_proof.md`.

- **F1 (evidence program docstring).** `evidence/main.py` item 2 says the
  orbit of 3 attaining C(3) means "the unconditional cap is unimprovable".
  Read as a statement about the cap function, it is false: equality holds
  only at k_p in {1, 3}, and at k_p = 2 the largest realized value is
  64/45 < 40/27 (section 4, S2). The statement claims no sharpness.
- **F2 (Scope paragraph).** "nothing bounds D_p from above" is false read
  literally: an odd step of C is always followed by a halving, so
  k_p <= (p + 1)/2 and D_p <= (1/2 - alpha) p + 1/2. The intended sense is
  that this claim gives no upper bound.

The reviewer's two advisory notes (the proof's "machine-checked termwise"
for a finite check of a fully proved inequality, and the Conventions sentence
on certificate forms against the classical H_m bound) are wording points; I
agree neither affects any clause.

## 6. Dependency standing

As of 2026-10-07, `depends_on` is empty and the proof consumes no ledger row
(section 2). Part (e) is met. The named rows of `wiki/standing.md` give L10
(parity words above floor), L29 (divergence dichotomy) and L31 (divergent
boundary conditions) as proved at tier 1 and L44 (obstruction
stratification) as proved at tier 0; none is a premise, so no later change
to them can make this acceptance stale.

## 7. Conditions

1. **Record index.** Before the record is filed, the folder needs an
   `_index.md` describing `report.md`, `check.py`, `output.txt`, `grade.md`
   and `grader_spot.py`. It states that the commissioner filed `report.md`
   verbatim from the reviewer's returned text on 2026-10-07 at 21:38Z, that
   the extraction `tmp/review_L63/subject.md` was ignored scratch and is not
   retained, and that the subject is the three repository paths named above
   as they stood on 2026-10-07.
2. **Card standing.** This grade is the tier-1 acceptance for the statement
   as frozen on 2026-10-07. The card cites this grade and `report.md`, names
   the reviewer and grader by role and model, and asserts no tier of its
   own. The earlier record under `evidence/verify/refutation_review/` covered
   the statement as it stood on 2026-09-18 and does not warrant the repaired
   statement; the Standing and Roadmap text must say which record warrants
   the current tier, in the same change.
3. **Optional repairs.** If F1 or F2 is repaired, make exactly these edits
   and disclose each on the card as a change to reviewed text outside the
   `statement:` field; this acceptance then stays in force:
   - F1, in the `evidence/main.py` docstring: replace "so the unconditional
     cap is unimprovable." with "so the cap is attained at k_p = 3 and cannot
     be lowered there."
   - F2, in the Scope paragraph: replace "and nothing bounds D_p from above."
     with "and this claim gives no upper bound on D_p."

   Any other edit to the subject, and any edit to the `statement:` field,
   is read under `docs/verification.md` "Grading and claim standing".

## Grader independence facts

Read: the grading assignment; `tmp/review_L63/subject.md`; the L63 card
`_index.md` whole (to compare with the extraction; as grader I am not blind,
and its Standing text was not used for any ruling here), `_proof.md` and
`evidence/main.py`; this folder's `report.md`, `check.py` and `output.txt`;
the reviewer's returned text, for the byte comparison; `docs/verification.md`
in full and `docs/anatomy.md` "Tiers"; the L10, L29, L31 and L44 rows of
`wiki/standing.md`; and two grades on another claim (L22) for format only.
Not read: `evidence/_index.md`, `evidence/verify/_index.md`, or anything under
`evidence/verify/refutation_review/`. Wrote only `grade.md` and
`grader_spot.py` in this folder. Received no messages; delegated nothing.
