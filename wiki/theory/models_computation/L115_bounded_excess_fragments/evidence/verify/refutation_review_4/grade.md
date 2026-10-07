---
name: theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_4/grade
title: L115 — grade of the cycle-4 refutation-charge review
desc: |
  Grade of the fourth L115 refutation-charge review by a separately spawned
  fresh-context grader (Claude Opus 5.5): assignment checked against the
  exclusions, the named report found absent, the reviewer's three code legs
  and the author evidence rerun, the load-bearing steps re-derived exactly;
  grade VOID (no report, so no contract part is met), no tier asserted.
tags: []
sources: []
created: 2026-10-07T20:27:31Z
updated: 2026-10-07T20:27:31Z
---

# L115 — grade of the cycle-4 refutation-charge review

***

Grader: separately spawned fresh-context session, Claude Opus 5.5. Distinct
from the author and from the reviewer; spawned with only this grading
assignment. Read `docs/verification.md` whole and `docs/anatomy.md` "Tiers",
the frozen extraction, the evidence program, the reviewer's code legs in this
folder, the premises' rows in `wiki/standing.md`, and (as grader, not blind)
the card's `statement:` field and `_proof.md`, only to compare them with the
extraction. Nothing outside this folder was edited.

- **Report graded:**
  `wiki/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_4/report.md`
  — **absent.** The file did not exist when grading began (2026-10-07,
  20:06 UTC) and still did not exist at 20:27 UTC after a 21-minute wait. The
  folder holds only the reviewer's code legs `r4_windows.py`, `r4_bounds.py`,
  `r4_vacuity.py` and their `.out` files, last written at 20:03 UTC.
- **Subject:** the `statement:` field of
  `wiki/theory/models_computation/L115_bounded_excess_fragments/_index.md` and
  `wiki/theory/models_computation/L115_bounded_excess_fragments/_proof.md`,
  frozen 2026-10-07, with `evidence/main.py` and `evidence/util/fragments.py`,
  and the statement fields and standing rows of L47, L497 and L498, as carried
  in the extraction `tmp/review_L115/subject.md` (ignored scratch). No library
  sources.

## Grade

**VOID.** The report contract is "void if any part is missing", and here every
part is missing: there is no subject block, no independence section, no
restatement (a), no checklist verdicts (b), no weakest steps (c), no strongest
attack (d) and no dependency reading (e). Code legs without a report carry no
verdict, no independence record and no item-by-item checklist, so they cannot
warrant a tier however clean they run.

## Tier

**No tier is asserted.** This record warrants no tier for L115 as frozen on
2026-10-07. A tier needs a fresh review under a repaired assignment whose
report is filed in full.

## 1. Assignment check

The assignment meets items 1–7 of "Independence and the assignment": a
refutation charge; the claim and its convention by path; the consumed premises
L47, L497, L498; the exact subject by path and freeze date with the
extraction's path; the full contract by reference to `docs/verification.md`
whole; the durable home; the dependency-standing instruction; and the
single-claim, fresh-blind-cycle statement (no prior attacks given, so item 7's
second-cycle material is correctly absent). It excludes the card's Standing,
Status, History and Roadmap text, its tier, the evidence index and every
earlier review. It carries no author advocacy, plans or sibling verdicts.

**Premise list re-derived from the frozen bytes.** The statement links L47
(cocycle objects), L497 (part (ii) blocks; part (iii) lower input) and L498
(part (iii) upper input); the proof uses L47's death ledger (iv) and Terras
bridge (iii), L497 (i) and (iii), and L498 (b)–(c). L48 appears only inside
the premises' own statements, not in L115's statement or proof. The list
L47, L497, L498 is complete; no assignment defect.

**Extraction against the live tree.** The extraction's statement field equals
the card's `statement:` field, and its proof section equals `_proof.md`
(compared on 2026-10-07 at about 20:20 UTC). The extraction carries only the
allowed cut.

## 2. Independence check

Not gradeable: with no report there is no record of what the reviewer read,
whether the frozen subject stayed unchanged, or whether any exposure occurred.
The leg docstrings name only allowed material (the claim's evidence, L47, L497).

## 3. Mathematical checks (grader's own; they do not cure the void)

**Author evidence.** `evidence/main.py` (full mode) rerun from the tree:
37/37 checks pass, about 3 s.

**Reviewer legs.** `r4_windows.py`, `r4_vacuity.py` and `r4_bounds.py` rerun
from this folder; each exits 0 and its output is byte-identical to the filed
`.out` file.

**Grader's re-derivations** (`grader_check.py` in this folder, exact integers,
exits 0):

- Part (i). The excess moves (−1 at jump/even, 0 at jump/odd and
  non-jump/even, +1 at non-jump/odd) give the truncation exactly; each confined
  parent loses at most one child, so Shed + Esc ≤ S_E(j−1) and S_E is
  nondecreasing in k. The gate holds because i − nu(i) has increments
  1 − s_i ∈ {0, 1}.
- Part (ii). S_E(j+L) = Σ_e colsum_e(w) g_j(e), so it lies between mincol·S_E(j)
  and maxcol·S_E(j). Lower chain: tL ≥ k − L. Upper chain:
  (num/den)^{tL} 2^r = (num/den)^k (den/num)(2den/num)^r ≤ (num/den)^k (2den/num)^L,
  using r ≤ L − 1 and 2den/num ≥ 1. The script checks both chain bounds
  against the true S_E(k), k ≤ 200, at L ∈ {4, 6, 8}. The actual driving word
  shows exactly L + 1 windows (513 for m = 3, 257 for m = 5, j < 6000), so
  min/max over those windows equals min/max over L497's blocks. The certificates
  re-pass at m = 3, E ∈ {2, 4, 5, 6, 12}, and at m = 5, E ∈ {2, 4}.
- Part (iii). Telescoping L47 (iv) gives the death sum. L497 gives
  N_3(J)/2^J ≥ c u^J. L498 gives r3/2 < 966/1000 = vhat. The integer form of
  P(J) matches. The step factor is 4,750,000 > 4,665,780. P(18409) holds and
  P(18408) fails. In the share bound, (num/den)^{j−1}/2^j ≤ ½(num/(2den))^J
  because j − 1 ≥ J and num/den < 2. This yields the stated closed form
  (2den/num)^512 (19/10)^512 J (10num/(19den))^J. For E ∈ {2, 4, 5, 6}, the
  uppers 7/4, 28/15, 17/9, 243/128 are all below 19/10. The uniformity-failure
  sentence holds: an all-k lower bound at rate 19/10 rules out an all-k upper
  bound at any rate below 19/10.
- Parts (iv)–(v). The balanced ray has a_1 = 1 = nu(1) and then follows the
  jumps. 3^12 = 531441 > 524288 = 2^19 and 5^7 = 78125 > 65536 = 2^16. The ray
  is realized by classes mod 2^k only; no integer realization of the infinite
  ray is asserted, so there is no 2-adic transfer.

**Observation for the next cycle (recorded, not ruled).** Part (ii)'s
parenthetical says "the E = 32 upper is vacuous: L = 256 is too short to
separate from 2". In the claim's own units, maxcol_32 at m = 5, L = 256
satisfies maxcol·1000^256 < 1999^256, while 1998/1000 and the ladder's
511/256 fail. So the L = 256 window does separate the E = 32 fragment from
rate 2 (rate about 1.9985). Only the ladder's resolution cannot. The reviewer's
`r4_vacuity.py` reaches the same exact result, and `grader_check.py` reproduces
it by a separate route. Read literally, the "too short" clause is false. The
recorded 2/1 certificate itself is correct and vacuous. With no report, this
grade makes no ruling on whether this is a statement defect. The commissioner
of the next cycle should decide whether to repair the clause, which would make
a new frozen subject, before re-commissioning.

## 4. Dependency standing — reading at grading

`wiki/standing.md` on 2026-10-07: L47, L497 and L498 are each `proved`, tier
1, with no stale mark. This reading is recorded only. It warrants nothing
here, because the grade is VOID.

## 5. Conditions

- No tier from this record. L115's standing must not cite this folder as an
  acceptance.
- Any tier-1 assertion for L115 needs a fresh blind refutation-charge review
  under a repaired assignment, with its report filed in full at its named path,
  and then a fresh grade.
- The reviewer's code legs here stay as unreported checks. They carry no
  verdict.
