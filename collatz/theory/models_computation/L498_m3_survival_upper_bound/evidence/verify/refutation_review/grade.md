---
name: theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/refutation_review/grade
title: Grade of the L498 refutation-charge whole-claim review
desc: |
  Grade of the L498 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence checks
  (the disclosed exposure ruled not a breach), exact re-derivations of the
  Beatty floor, the assembly's strictness and the certificates, reruns of the
  author evidence and two planted controls, L48 ruled not load-bearing; grade
  PASS, tier 1 asserted once L47 stands at tier at least 1 with no stale mark,
  L47 first, with filing conditions.
tags: []
sources: []
created: 2026-09-18T07:05:00Z
updated: 2026-09-18T07:05:00Z
---

# Grade of the L498 refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Distinct
from the author and from the reviewer; given only this grading assignment.

- **Report graded:**
  `collatz/theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/refutation_review/report.md`
  (reviewer: fresh-context session, Claude Fable 5.1; verdict
  **refutation-failed**).
- **Subject:** the paths named below as of 2026-09-18, read at a read-only
  worktree of the repository as it stood on that date (clean status).
  Paths:
  `collatz/theory/models_computation/L498_m3_survival_upper_bound/_index.md`
  (statement field lines 16-40; Conventions 82-92; Scope 94-103),
  `.../L498_m3_survival_upper_bound/_proof.md` (95 lines),
  `.../L498_m3_survival_upper_bound/evidence/_index.md`,
  `.../L498_m3_survival_upper_bound/evidence/main.py` (153 lines),
  `collatz/theory/models_computation/L47_survival_sturmian_cocycle/_index.md`
  (statement field),
  `collatz/theory/models_computation/L48_b_blindness_theorem/_index.md`
  (statement field), `collatz/standing.md` rows L47, L48, L498.
- **Law read:** `wiki/verification.md` (whole page) and `wiki/anatomy.md`
  section "Tiers" (lines 280-322 as of 2026-09-18).

## Grade

**PASS.** The report meets the full report contract, its independence record
is intact, and its verdict **refutation-failed** is warranted by what I
re-derived and reran myself (below). No finding in the report, and nothing I
checked, touches the truth of any sentence in the frozen statement field or
any step of the five-step proof.

## Contract check

Every required part is present and identifiable:

- **Subject block:** reviewer role and independence facts; frozen commit
  (short and full object); repository-relative paths with line counts; claim
  scope and convention (T-form shortcut, survival test, N3, nu3, R, exact
  comparisons); independent code location and rerun instructions
  (`independent.py`, `python3 independent.py`, about 70 s, exit 0,
  transcript `independent_run.txt`; six planted-defect copies recorded as
  diffs in `mutants_run.txt`, which is also their transcript). Present.
- **Independence section:** allowed set named and what was actually read;
  frozen subject unchanged; no messages, no delegation, no excluded search;
  one exposure disclosed (the card's Standing paragraph, ruled on below).
  Present.
- **(a) Restatement:** in the reviewer's words, preserving the for-every-k
  quantifier on (a), (b); the k-free clause (c); the unique-positive-root
  reading of r3; the exact isolating interval; the consequence sentence; the
  upper-bound-only disclaimer; the (3, +1)/(3, -1) convention. I re-mapped
  each against the statement field at lines 16-40: faithful, nothing added,
  nothing dropped.
- **(b) Checklist verdicts:** all seven canonical failure modes, all twelve
  named patterns, the Collatz-specific 2-adic item, and the two neighbouring
  disciplines each carry an explicit verdict. No silence.
- **(c) Weakest steps:** three re-derived (Step 3 floor, Step 4 strictness,
  Step 5 upper endpoint). Present.
- **(d) Strongest attack:** the floor-equality points k = 19 and k = 84 as the
  lever against Step 4's strict inequality, plus the 2e-5 margin of the upper
  endpoint; why each failed is explained with witnesses. Present.
- **(e) Dependencies:** standing rows quoted from the frozen ledger; what the
  proof consumes (nothing from L47/L48) separated from what the statement
  consumes (L47 (iii) for the class-count identification; L48 as a scope
  remark); both current and prospective readings reported for L47. Present.
- **Numbered findings:** six, each classified and with a witness. Present.
- **Verdict:** refutation-failed, spelled in full. Present.
- **Limitations** and **Independence facts:** present.

Attacks: twelve are listed and each has an outcome; five (2, 3, 5, 6, 7)
re-derive proof steps, one (10) is a structurally different reproduction of
N3(k), one (11) is a mutation study of the author's harness, one (12) attacks
a proof-page consequence sentence. This is a serious attack set, not
agreement.

Consumed-row check: the frozen statement cites L47 and L48 only; the proof
cites none. The Conventions paragraph names L21 only as the object L47's
bridge connects to, and the Scope paragraph names L497 only as the matched
lower bound. Neither is consumed by L498's statement or proof. No omitted
consumed row; no assignment defect on that count.

## Independence check

- **Read set.** The report discloses the extraction folder, `tools/`
  (harness the evidence imports, plus listings), and the two law pages. I
  diffed the extraction against the frozen worktree: `_proof.md`,
  `evidence/_index.md` and `evidence/main.py` are byte-identical;
  `premises/L47_statement.md` and `premises/L48_statement.md` are the frozen
  statement fields with a one-line header prepended; `standing_rows.md` is
  the three frozen rows; `statement.md` is the statement field plus the
  card's Conventions, Scope, Area frame, How to verify, Standing, Roadmap and
  Research paragraphs (the Significance paragraph was withheld). The reviewer
  read what the assignment supplied.
- **Content test.** Nothing in the report could only have come from excluded
  material. The L497 mention is in the extracted Scope paragraph; the
  `tighten_the_relaxation` door and the entropy-floor sentence are in the
  extracted `_proof.md` and Roadmap; the remark about filing after L47's
  acceptance and about a parallel L48 review comes from the assignment's
  dependency-standing instruction (contract item 6), not from reading
  sibling reviews. The report's line-number citations (16-40, 82-104, 95
  lines, 153 lines), which the reviewer says were not checked against the
  card, are correct.
- **Disclosed exposure, ruled not a breach.** The extraction carried the
  card's Standing paragraph, which describes an earlier, unretained review
  ("re-derived the whole chain ... through k = 600 ... nothing refuted"). The
  reviewer disclosed this. Ruling: the paragraph is committed text of the
  subject card as of 2026-09-18, and the checklist item "Verifier quotations
  are claims" obliges the reviewer to audit it (Finding 4 does). It is the
  same claim's own card, not a sibling verdict, not private author narrative,
  and it asserts no tier. I note that the reviewer's sweep bound k <= 600
  matches the paragraph's figure; whether chosen to test the paragraph's
  "12.5x" sentence or by influence, the report's attack coverage is
  demonstrably its own: the floor-equality lever at k = 19 and 84, the six
  planted defects, the decorative-leg audit, the t < 1 direction control and
  the 306/485 probe appear nowhere in that paragraph. Independence stands.
- **No delegation, no messages, subject unchanged:** as disclosed; the
  worktree still held the repository as it stood on 2026-09-18, with a
  clean status, at grading time.

## Mathematical check (my own, not taken on trust)

Rerun of the author's evidence from the frozen worktree
(`PYTHONPATH=<worktree> PYTHONDONTWRITEBYTECODE=1 python3 main.py`, Python
3.13.12): `--quick` 13/13 green, exit 0, 0.06 s user; full 13/13 green,
exit 0, 0.07 s user. The reproducibility note ("~0.07 s / ~0.08 s") holds.

Re-derivations, all exact (integer or `Fraction`), run by me:

1. **Step 3 (Beatty floor), the tightest step.** nu3(k) is the least a with
   3^a > 2^k, so 3^{nu3(k)} > 2^k gives nu3(k) > k log_3 2. I1 (3^41 < 2^65)
   gives 41/65 < log_3 2. Hence 65 nu3(k) > 41 k with both sides integers,
   so 65 nu3(k) >= 41 k + 1. Verified I1 and its sharpness (3^42 > 2^65,
   3^41 > 2^64); verified the floor for k <= 20000 with nu3 computed by
   binary search on exact powers (a third primitive, distinct from both the
   author's incremental loop and the reviewer's log-plus-correction): minimum
   slack 1, attained exactly at k = 19 (nu3 = 12) and k = 84 (nu3 = 53), as
   the report states.
2. **Step 4 (assembly and strictness).** tail(k) <= (1+t)^k / t^{nu3(k)} at
   t = 41/24 verified for k <= 400; the base identity
   (65/24)^65 / (41/24)^41 = R verified as a `Fraction`; and the spare factor
   the strict "<" rides on, tail(k)^65 <= R^k (24/41), verified for
   k <= 400 including the floor-equality points k = 19 and k = 84.
3. **Step 5 (certificates).** I2 and both isolating endpoints verified by
   fresh big-integer cross-multiplication; sharpness verified (1931 fails
   above, 19320 fails below); 966/1000 = (1932/1000)/2 exactly, so the
   density consequence follows from the upper endpoint with no rounding.
4. **Class-count identification (the statement's use of L47 (iii)).** For
   k <= 14 I iterated the actual maps T_{3,+1} and T_{3,-1} on every residue
   0 .. 2^k - 1 for k steps, tracking 3^{a_i} > 2^i, and counted never-dipped
   classes: both rigs give (1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367,
   734), equal to the direct word count and to the card's prefix. This is a
   spot-check of the identification, not a proof for all k; the all-k
   identification is L47 (iii)'s content (see Dependencies).
5. **The chain by a fourth route.** A dictionary DP over ones-count with the
   survival test applied directly agrees with direct enumeration for k <= 14
   and satisfies (a), (b) and N3(k) 1000^k < 1932^k for k <= 400.
6. **Findings.** Finding 1: 3^306 < 2^485; 485 nu3(k) >= 306 k + 1 for
   k <= 20000; with t' = 306/179 and R' = (1+t')^485 / t'^306, R'^65 < R^485
   exactly, i.e. r' < r3; 12/19, 41/65, 53/84, 306/485 are consecutive
   convergents of log_3 2. The proof page's sentence "any strict improvement
   of the rate bound must re-consume prefix structure" is false as written;
   the Roadmap's entropy-floor sentence is the correct version. Confirmed.
   Finding 2: `main.py` lines 123-124 compare 966/1000 <= 966/1000 and lines
   145-147 repeat the lower-endpoint predicate; both legs are decoration.
   Confirmed by reading. Finding 3: I reran the planted copies
   `m2_dp_doubled_past_prefix.py` (13/13 green, exit 0) and
   `m5_floor_plus2.py` (leg B fails, exit 1), whose diffs are in
   `mutants_run.txt`; the minimum of
   tail(k)/N3(k) over k in 15..48 is 3.26, so a factor-2 miscount past the
   prefix is invisible to leg E. Confirmed. Findings 4-6 are correct
   readings of the card text.

Nothing false was found in the statement field, the proof, or the report.

## Dependency reading identified

- **Live ledger at grading time** (the main checkout holding the repository
  as it stood on 2026-09-18, the frozen state): L47 proved, tier 0; L48
  proved, tier 0; L498 proved, tier 0; no `standing: stale` mark on any of
  the three cards. Sibling review reports for L47 and L48 exist in the same
  scratch batch but carry no filed grade yet.
- **L47 (iii)** is load-bearing for one statement-field sentence: N3(k) "equal,
  by the Terras bijection (L47 (iii)), to the number of never-dipped residue
  classes mod 2^k", and therefore for the "never-dipped class density"
  reading of the consequence. It is not load-bearing for the proof of (a),
  (b), (c), the r3^k form or the density inequality as word-level facts,
  which I confirmed are self-contained. Under the **current** standing (L47
  at tier 0) that sentence rests on a tier-0 load-bearing citation and (e)
  is not satisfied for it. Under the **prospective** standing (L47 accepted
  at tier 1 first) (e) is satisfied. The applicable reading is the one at
  L498's filing, under the law's ordering rule for separate reports accepted
  together: promote the cited claim first, then the consuming claim, and
  record the ordering on both cards.
- **L48** is ruled **not load-bearing**: it appears only in the statement's
  parenthetical "(equivalently (3, -1): every object below is b-blind, L48)"
  and the `[map: ...; b-blind]` tag. Every object in the statement is defined
  without reference to b, and the b-independence of the class count is
  already a clause of L47 (iii) ("the same count for every odd b"). Removing
  the parenthetical leaves every asserted inequality and the identification
  intact. Its tier does not gate L498's promotion.

## Tier

**Tier 1 asserted, effective on the conditions below.** This PASS on a
refutation-charge whole-claim review with verdict refutation-failed is the
tier-1 acceptance under `wiki/verification.md` (Independence and the
assignment; Grading and claim standing) and `wiki/anatomy.md` (Tiers). The
card records the tier citing this grade and asserts none of its own. The
grader asserts no tier 2: no Lean declaration exists for L498 as of
2026-09-18.

## Conditions at filing

1. **Ordering (gates the tier).** L47 must stand at tier >= 1 with no
   `standing: stale` mark in the live claim ledger before L498's record is
   filed, and both cards record that L47 was promoted first. If L47 is not
   at tier >= 1 at filing, this grade remains PASS but no tier is asserted:
   L498 stays at tier 0 with this PASS-graded record filed, and its standing
   prose says the promotion waits on L47's row.
2. **Durable record.** File under
   `collatz/theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/`:
   the report, this grade, the reviewer's `independent.py` with its
   transcript, and the six planted-defect copies (at least
   `m2_dp_doubled_past_prefix.py`, the witness for Finding 3) with their
   transcript. The reviewer's reproduction leg is scratch until filed; a
   scratch-only implementation does not satisfy the recomputation
   requirement. The record identifies its subject by its date, 2026-09-18,
   and the paths above, with no per-file hashes, and names reviewer and
   grader by role and model only.
3. **Standing paragraph.** Replace the card's description of the earlier,
   unretained review with the retained record (Finding 4), citing the report
   and grade by path and the subject by date; update the Roadmap's tier-1
   item in the same change.
4. **Proof-page commentary.** Correct or qualify the sentence "So any strict
   improvement of the rate bound must re-consume prefix structure" in
   `_proof.md` (Finding 1), for example to the Roadmap's entropy-floor form.
   The record states that the review examined the text of 2026-09-18; the
   statement field and proof steps are unchanged by this repair.
5. **Flagged, not required for the tier.** The two decorative evidence legs
   (Finding 2) and leg E's prefix-only anchoring (Finding 3) may be repaired
   in a later change; if they are, the record keeps the text of 2026-09-18 as
   the reviewed subject.
