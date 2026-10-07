---
name: theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_3/grade
title: 'Grade: L335 refutation review 3'
desc: |
  Grade of the L335 refutation-charge review of the statement frozen on
  2026-10-07, by a fresh-context grader distinct from author and reviewer
  (Claude Opus 5.5): assignment, contract and independence checks, the
  verbatim filing confirmed, two exposures ruled immaterial, reruns of the
  author evidence and four legs, an own word-class census, re-derivations,
  F1 confirmed as framing; grade PASS, tier 1 asserted with conditions.
tags: []
sources: []
created: 2026-10-07T21:46:42Z
updated: 2026-10-07T21:46:42Z
---

# Grade: L335 refutation review 3

***

- **Grader:** a separately spawned fresh-context grader, model Claude Opus
  5.5. It is distinct from the author and from the reviewer. It was given
  only this grading assignment.
- **Report graded:** `report.md` in this folder
  (`wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_3/`),
  with the reviewer's four legs and their outputs beside it. The reviewer
  was a fresh-context reviewer, model Claude Opus 5.5. Its verdict is
  **refutation-failed**.
- **Filing facts:** the reviewer's tool harness let it write its legs but
  not its report, so it returned the report's full text. The commissioner
  filed that text verbatim as `report.md` on 2026-10-07T21:38Z, before
  this grade. On 2026-10-07 the grader compared the filed file with the
  returned text, which the commissioner kept outside the repository. They
  are byte-identical, including the final newline.
- **Subject:** L335 as frozen on 2026-10-07. This is the `statement:` field
  of `wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index.md`
  (the card has no Conventions or Scope paragraphs),
  `wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/_proof.md`,
  and the evidence program
  `wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/main.py`
  (its `_index.md` and `evidence/verify/` excluded). It also includes the
  statement fields and `wiki/standing.md` rows of L325, L329 and L330.
  There are no library sources. The reviewer read the commissioner's
  extraction, an ignored temporary file that is not retained.
- **Grade: PASS.** **Tier asserted: 1**, for the statement as frozen on
  2026-10-07, under the conditions in section 9.

## 1. The assignment

I checked the reviewer's assignment against the seven items and the
exclusions of `docs/verification.md` "Independence and the assignment".

- Item 1 (a refutation charge) is present.
- Item 2 names the whole statement field and its in-statement convention.
  It lists the consumed rows L325, L329 and L330, derived by the
  commissioner. My own reading of the frozen bytes agrees:
  - L329 (setting, (a), (b), (c)) and L325(a) are load-bearing.
  - L330(e) is only compared.
  - L327 is cited only as a limitation (section 6).
  - The GUARD names L320's lane only to exclude it.

  No consumed row is missing.

- Item 3 names the subject paths, the freeze date, the extraction's path
  and the standard cut. The card's Standing, Status, History, Roadmap,
  tier, evidence index and earlier records are all excluded.
- Items 4, 5 and 6 are present: the whole of `docs/verification.md`, the
  "Tiers" section of `docs/anatomy.md`, the durable home, and dependency
  standing at verdict filing.
- Item 7 says this is a single claim and a fresh blind cycle on a repaired
  statement. Under "Grading and claim standing", a repaired statement is a
  new frozen subject that takes a tier only from a fresh blind review.
  This is therefore a first cycle on a new subject, not a second cycle on
  the old one. No prior-cycle attacks were owed, and none were supplied.
- **Exclusions.** The assignment carries no author plans, advocacy,
  motivating narrative, sibling verdicts or earlier reports. The phrase
  "repaired statement" says that a repair happened but not what it was.
  It carries no mathematical content.
- **One gap in item 6.** On 2026-10-07 the statements of L325 and L330 were
  also repaired. Each has a fresh report filed in this batch, and neither
  is graded yet. The assignment did not tell the reviewer that these two
  dependency grades were pending. Section 7 resolves this. It affects the
  tier's timing, not the report's validity.

## 2. Subject fidelity

- I parsed the card's front matter. The extraction's statement text equals
  the live `statement:` field exactly.
- The extraction's proof section equals the body of `_proof.md` exactly.
- The extraction's three premise statement texts equal the live
  `statement:` fields of the L325, L329 and L330 cards. Its three premise
  rows equal the live rows in `wiki/standing.md`: all three read proved,
  tier 1, with no stale mark.
- The extraction was written at 2026-10-07T21:21Z. `_proof.md` and
  `evidence/main.py` were last modified at 21:03Z and the card at 21:09Z,
  all before the extraction. So the reviewer read the frozen text.
- Leg D found the author program's plant site unchanged.
- **Ledger out of date.** The rows for L325 and L330 in the generated
  ledger `wiki/lemmas.md` still carry their statements from before the
  2026-10-07 repair. Their card fields and the extraction carry the
  repaired text. The ledger needs regenerating before integration. This
  does not affect the subject.

## 3. The verbatim filing

**Ruling: a report written during the blind cycle and filed verbatim by
the commissioner meets the contract.**

- The contract governs the report's content and the durability of the
  record. It does not govern who performs the file write.
- The text is the reviewer's own, returned at the end of the blind cycle
  with its verdict. The commissioner added, removed and changed nothing;
  the filing facts above record the byte-identical comparison.
- Filing it is not communication into a blind review. It happens after the
  verdict and carries no mathematical content.
- The legs were written by the reviewer into this folder at 21:30Z to
  21:33Z, before the filing. That matches the report's statement that it
  wrote only into this record folder. All four reproduce their filed
  outputs exactly (section 6).
- The returned copy is kept outside the repository, so it is not a
  citation of this record. The filed `report.md` is the record.

## 4. Contract check

| Part | Present | Note |
| --- | --- | --- |
| Subject block | yes | Role, fresh context and model; subject paths and freeze date; scope (a)-(g) with the convention; four legs with rerun lines and expected run times. |
| Independence section | yes | Separation, the material read and not opened, subject unchanged, two exposures disclosed. |
| (a) Restatement | yes | (a)-(f) are restated clause by clause with every quantifier ("every m >= 1, j >= 2", "all j >= 2, L >= 2", "every 2 <= L_0 < L*(j)"). (g), the GUARD and the FENCES appear only as "as in the frozen text". That is thin, but each fence sentence is quoted and attacked later (F1, the (e) L327 analysis, and the finite-verification and relaxed-system verdicts). The GUARD is borne out by the (e) derivation of consumed rows from the frozen bytes. Not void. |
| (b) Checklist verdicts | yes | All seven canonical modes, all twelve named patterns, the Collatz-specific 2-adic item and both neighbouring disciplines, each with an explicit verdict or "not applicable". |
| (c) Weakest steps | yes | Three steps: the counting step of (c), the constancy of itineraries on arcs in (b), and the interface at gamma_j. The Abel layering of (e) is also re-derived. |
| (d) Strongest attack | yes | Suffix counting against the dwell-cap fence (F1), with the reason it is not a refutation; five further attacks that failed. |
| (e) Dependencies | yes | Consumed rows derived from the frozen bytes; L327 disclosed with both readings; the standing reading table as of 2026-10-07. |
| Findings | yes | Six findings (F1 major, F2-F6 minor), each with witness or argument. |
| Verdict in full | yes | refutation-failed. |
| Retained code | yes | Four legs with outputs; exact integers and Fractions on every verdict path; each leg names its failing input. |

No part is missing.

**Path note.** The report names the extraction at
`tmp/review_L335/subject.md`. That path is ignored and does not resolve
in a clone. Section 2 shows the extraction's statement and proof equal
the named repository files as they stood on 2026-10-07. The record's
index page must say so (condition 4).

## 5. Independence

- **Separation.** The reviewer received only the assignment. It spawned no
  agents and sent no messages. It did not open the card, the evidence
  index or any earlier record.
- **Exposure 1: a directory listing.** The reviewer saw the file names of
  the earlier records under `evidence/verify/`, but not their contents.
  Names such as `chain_death.py`, `plants/p1_law_minus1`, `leg_ab.py` and
  `grade.md` reveal that earlier records exist and that earlier reviewers
  used planted tests.
- **Exposure 2: L335's own row.** A grep of `wiki/standing.md` printed
  L335's row (proved, tier 1).
- **Content test.**
  - Nothing in the report could only have come from these names or from
    that row.
  - The j = 2 chain death is in the frozen statement itself.
  - Leg D's plant (a doubling map replacing the forward map) differs from
    every plant name listed. It follows the checklist's decoration item.
  - The main attack, F1, uses no evidence material. It appears in neither
    earlier record's file names. Neither earlier cycle reached it, as the
    card's Standing (which I read as grader) shows.
  - Knowing the row read tier 1 did not weaken the charge. The report
    pushed a major finding against the statement's framing and five minor
    ones.

  **Ruling: both exposures are immaterial.** The record's index page and
  the card's Standing must state them and this ruling (condition 4).

- **Grader's own independence.** I am a separate fresh-context session. I
  read the card's Standing and the earlier grade only as grader, after
  confirming the frozen subject. I did not use them as a source for any
  check.

## 6. Grader's checks and re-derivations

**Reruns** (from the repository root on 2026-10-07):

- The author program, `uv run --no-sync python
  wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/main.py`,
  with and without `--quick`, exits 0 with `ALL CHECKS PASS (20 checks)`
  both times (about 0.2 s each).
- `leg_a_cylinders.py`, `leg_b_integers.py` (j = 2..24), `leg_c_arith.py`
  and `leg_d_decoration.py` each exit 0 and reproduce their filed `.out`
  files exactly.
- I read each leg's code. Each recomputes from definitions in exact
  arithmetic and names a failing input.
  - Leg A refines cylinders forward and raises an error when its cap is
    exhausted.
  - Leg B's (e) check uses a truncated tail, which is a lower bound of
    delta', so the check is stricter than the claim.
  - Leg C enumerates words instead of using the recurrence.
  - Leg D plants a defect in a temporary copy and removes it.

**Grader's own program**, `grader_checks.py`, filed beside this grade with
its output `grader_checks.out`. It uses exact integers and the standard
library only. Rerun it from the repository root with
`uv run --no-sync python <this folder>/grader_checks.py [JMAX]`, which
defaults to j = 2..18 and takes under 1 s.

- It counts N_j(L) = #{odd x in B_j : dwell_j(x) >= L} by a route
  different from leg B. For each word with no 11 and no 222, it builds
  the word's residue class mod 2^{E_w} bit by bit. This is the
  constructive Lemma T: T^n(r + 2^n) = T^n(r) + 3^{#odd}, so exactly one
  lift has the required parity. It then tests the class members forward.
- It compares that count with a plain forward iteration of every odd x,
  for every L up to max dwell + 1. The two routes agree everywhere, and
  every count meets 2^{j - E_min(L)} + L (G1).
- It checks the suffix identity dwell_j(x') = dwell_j(x) - 1 on every
  continuing step, and the F1 cap max dwell <= 2 L*(j) - 1 (G2).
- It checks the F2 witness (G3), the j = 2 chain death and the three
  length-2 words 12, 21, 22 on [4, 5), [5, 19/3), [19/3, 8) (G4), and the
  four delta' displays with an explicit remainder bound (G5).
- I planted three defects in copies of the program: a count off by one,
  a dwell cap of L* - 5, and dropping the valuation test. Each turned its
  check to FAIL.

**Re-derivations by hand:**

1. **(a)(iv).** For odd j, 2^{j+2} = 2 (mod 3), so b_j = gamma_j - 1/3. For
   even j, b_j = gamma_j - 1. Either way no integer lies strictly between
   them. For even j, 3 gamma_j + 1 = 2^{j+2}, so v = j + 2 >= 4. The next
   odd point is 1, and dwell_j(gamma_j) = 1. A continuing point is
   therefore never gamma_j, and each continuing step equals f with
   valuation equal to the region letter (L329(a)).
2. **(b).** On C_j, f is continuous at gamma_j: the left limit is
   2^{j+1}, which is identified with f(gamma_j) = 2^j. f is discontinuous
   only at the seam, and f^{-1}(seam) = {gamma_j}. So every
   discontinuity or letter change of f^i, for i < m, lies in
   S_m = {seam} together with f^{-k}(gamma_j) for k < m. Injectivity
   leaves at most one point per level, so |S_m| <= m + 1. Both cells and
   both branch domains are closed on the left, so a cut point carries its
   right arc's word. Hence p_j(m) <= m + 1. For F5, p_j is nondecreasing
   in m (every realized length-m word restricts to a realized shorter
   one), so the three length-2 words give p_2(m) >= 3. That makes
   "p_2(m) = 3 for all m >= 2" true.
3. **(c).** A point with dwell >= L has an f-itinerary of length L - 1
   equal to its valuation word w. w has no 11, so E_w >= E_min(L). By
   Lemma T the realizers of w lie in one class mod 2^{E_w}. Such a class
   meets a half-open interval of length l in at most l/2^{E_w} + 1
   points. Summing over at most L arcs of total length 2^j gives
   2^{j - E_min(L)} + L.
4. **The comparison in (c).** Write t = 2^{j - E_min(L)}. If t >= 1/2,
   old - new >= W - L - 1/2. Otherwise old - new > W - L - 1/2. W(5) = 7,
   and W(m+1) - W(m) = W(m-4) >= 2 for m >= 5. So the new law is smaller
   for every L >= 6. Each of the seven points satisfies
   E_min(L) >= j + 1.
5. **(d).** At L* the bound is at most L* + 1/2, and H_j is an integer, so
   H_j <= L*. E_min(L) >= (3m - 1)/2 with m = L - 1, which gives
   L*(j) <= (2/3)(j+1) + 2.
6. **(e).** Abel layering gives sum_X dwell = L_0 |X| plus the sum over
   L_0 < L < L* of #{x in X : dwell >= L}. That is at most
   L_0 N(L_0) + sum N(L). Then:
   - delta'(5) = 5/64 + 5/448 = 5/56.
   - delta'(10) = 40/32768 + 12/229376 = 73/57344.
   - delta'(15) = (105 + 5)/(7 2^21) = 55/7340032.
   - delta'(20) = (560 + 12)/(7 2^30) = 143/1879048192.

   All four agree with the statement.
7. **(f).** The number of hover runs is at most H_j <= L*. Each has dwell
   at most D_j. The blocks below j_1 are finite, because x_k tends to
   infinity on a divergent orbit (L325(a)). Leg C's exact prefix gives the
   13/12 sum as about 0.355.
8. **F1, the suffix cap.** dwell_j is a function of the point. So the i-th
   point of a run of finite dwell D has dwell D - i. These points are
   distinct, because a repeat would be an in-block cycle with infinite
   dwell. Exactly D - L* + 1 of them have dwell >= L*. So
   D - L*(j) + 1 <= H_j <= L*(j), that is,
   dwell_j(x) <= 2 L*(j) - 1.

   On a divergent orbit the hover runs of B_j have disjoint suffix sets.
   So the block's hover dwell is at most L*(j)^2, and the hover mass
   beyond a finite prefix is at most
   sum_j L*(j)^2 2^{-j} <= sum_{j >= 0} (j+5)^2 2^{-j} = 76.
   The derivation is correct.

**Rulings on the findings.**

- **F1 (major): confirmed, and not a disproof.** I agree with the
  reviewer. Read literally, each affected sentence is true:
  - The FENCES sentence "no dwell cap of any shape is proved here" is true
    of what the text proves.
  - The end of (f) compares the capacity-order cap, which gives linear
    terms, with caps that suffice, such as 2^j/j^{2+eps}. That comparison
    is true.
  - (g) is labelled as not theorem content.

  A refuted-as-stated verdict needs a counterexample or a disproof, and
  there is neither. But the statement's framing that the hover channel
  stays open is wrong given its own (d). So this acceptance certifies
  those sentences only in their literal readings, and condition 3 makes
  the card say so. The cap and the unconditional hover-mass bound are a
  stronger corollary. Under "Consequence sentences are claim surfaces"
  they become a new claim with its own verification. This record does not
  certify them as a claim.

- **F2 (minor): confirmed.** The statement's own "equal to the dwell of
  any run entering at x", L329's run definition and the proof fix the
  odd-point reading of dwell_j. Under the literal T-orbit reading, dwell
  could only be smaller, so (c)-(e) would still hold as upper bounds. Only
  the "equal to" clause would fail.
- **F3 (minor): confirmed.** Check 2 of `evidence/main.py` cannot fail
  (leg D). The theorem (b) rests on its proof and on leg A.
- **F4 (minor): confirmed.** The datum's whole stated range is recomputed
  only by leg A, which is retained here.
- **F5 (minor): confirmed and filled.** See re-derivation 2.
- **F6 (minor): confirmed.** (g) is exploratory and uncertified by its own
  label.
- **L327: ruled not consumed.** Two citations mention it: the FENCES
  parenthetical "(the L327(c) ceiling applies)" and the proof's closing
  Remark. The fence sentence holds directly, because (c) constrains only
  L >= 2. A block with 2^{j-2} dwell-1 runs meets every bound of (c) and
  has block mass 1/4, which is not summable. So no proved inequality
  rests on L327, and its tier 0 does not fail (e).
- **L330: not load-bearing.** "which remains true" follows from (f)
  itself, since beta < 18/25 < 1.
- **GUARD: confirmed.** The proof cites only L325, L327, L329 and L330, so
  no sub-L3 strip-language result enters.

## 7. Dependencies at verdict filing

| Row | Live `wiki/standing.md` on 2026-10-07 | Use in L335 | (e) citation? |
| --- | --- | --- | --- |
| L329 | proved, tier 1, no stale mark; statement unchanged on 2026-10-07 | setting, (a), (b) no-11, (c) Lemma T, W and its recurrence | yes, satisfied |
| L325 | proved, tier 1, no stale mark; statement field repaired on 2026-10-07 in clause (c) only; fresh review `refutation_review_2/` filed, verdict refutation-failed, grade pending | (a): distinct values and x_k -> infinity on divergent orbits; (c)(5) only names the occupancy currency | yes, see below |
| L330 | proved, tier 1, no stale mark; statement repaired on 2026-10-07; fresh review `refutation_review_3/` filed, grade pending | (e) compared only | no |
| L327 | proved, tier 0 | limitation citation | no |

**Reading applied.** The live ledger reads tier 1 for L325, so (e) is met
on the current reading.

However, under "Grading and claim standing", a change to a statement
field makes the repaired statement a new subject. The record of
2026-09-18 does not warrant L325's text as repaired on 2026-10-07. That
warrant is the pending grade of L325's `refutation_review_2/`.

L335 consumes only L325(a). Clause (a) is unchanged by the repair and is
elementary: if x_i = x_k with i < k, the orbit is periodic from i, and a
periodic orbit is bounded. Even so, the tier law reads the premise's row,
not one clause.

**Ruling:** this tier assertion is conditional on L325's fresh grade, as
condition 1 states. It follows "grade and promote the cited claim first":
L325 is accepted first, then L335, and the ordering is recorded on both
cards. L330's pending grade does not bear on this acceptance.

## 8. Grade

**PASS.** The report meets the complete contract. Its independence record
holds, and both disclosed exposures are ruled immaterial. Filing the text
verbatim preserves the reviewer's report exactly.

The verdict refutation-failed is warranted:

- I re-derived every load-bearing step of (a)-(f).
- The author evidence and all four legs rerun as reported.
- My own word-class census exercises the exact mechanism of (c) by a
  route the reviewer did not use, and it found no defect.

**Tier asserted: 1**, for the statement field of L335 as frozen on
2026-10-07, under the conditions below. This acceptance covers:

- clauses (a)-(f) as theorem content;
- the GUARD;
- the FENCES in their literal reading (F1);
- the sharpness rider as a measured-range datum, true on its stated range
  by leg A.

Clause (g) is carried under its own exploratory label and is not
certified. This grade is the acceptance. The card cites it and asserts no
tier of its own.

## 9. Conditions

1. **L325 first.** This assertion takes effect only when two things hold:
   - L325 and L329 read tier at least 1 with no stale mark in the live
     ledger at the landing.
   - L325's tier for its statement as repaired on 2026-10-07 rests on a
     filed PASS grade of its fresh review `refutation_review_2/` that
     asserts tier 1.

   Record the ordering L325, then L335, on both cards. If that grade is
   VOID or asserts no tier, hold this acceptance until L325 regains
   tier 1 on a valid record. If L325(a) or any L329 clause consumed here
   is refuted, or its proof fails, L335 becomes stale.
2. **Retained legs.** The four legs with their outputs, and
   `grader_checks.py` with `grader_checks.out`, stay in this folder. The
   whole-range sharpness datum and the gap left by F3 rest on leg A, not
   on the subject's own evidence.
3. **Standing text (F1).** The card's Standing records the following:
   - The claim's own (d) yields, by the suffix argument,
     dwell_j(x) <= 2 L*(j) - 1 for every odd x of finite dwell, and an
     unconditional hover-mass bound sum_j L*(j)^2 2^{-j} plus a finite
     prefix.
   - So the FENCES sentence "no dwell cap of any shape is proved here",
     the end of (f) and (g)'s hover sentence are certified only in their
     literal readings, never as asserting that the hover channel stays
     open.
   - Any correction to those sentences changes the `statement:` field and
     is a new frozen subject.
   - The cap is a new claim needing its own verification.

   The Standing also records that (g) is uncertified, that L327 (tier 0)
   is a limitation citation only, and that L330 is only compared.
4. **Record page.** The record's index page names the reviewer and the
   grader by role and model only. It states that the report was returned
   by the reviewer and filed verbatim by the commissioner on
   2026-10-07T21:38Z. It states that `tmp/review_L335/subject.md`, named
   in the report, was an ignored temporary extraction that is not
   retained, whose statement and proof equal the named files as they
   stood on 2026-10-07. It also states the two exposures and the ruling in
   section 5.
5. **Ledger.** Regenerate `wiki/lemmas.md` (`collatz ledger`) before
   integration, so that the L325 and L330 rows carry their repaired
   statements.
6. **Non-binding repair items, none affecting the tier:**
   - (F2) reword the dwell_j definition to "before an odd point of its
     Syracuse sequence first falls outside B_j";
   - (F3) replace check 2 of `evidence/main.py` with a count of realized
     itineraries, as in leg A;
   - (F4) recompute the sharpness range in `evidence/main.py`, or relabel
     the check;
   - (F5) add the monotonicity line for p_2(m) >= 3 to `_proof.md`;
   - (F6) use budget phrasing for (g)'s forcing sentence.

   The edits to the statement field (F2 and F6) refreeze it. The edits to
   evidence and proof are disclosed on the card when made.
