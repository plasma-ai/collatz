---
name: theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_a9fa24a6a/grade
title: Grade of the L115 refutation-charge whole-claim review
desc: |
  Grade of the L115 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence
  checks, the grader's own exact re-derivation of the clause (ii) witness
  and of the anti-coverage inputs, reruns of the author evidence and of the
  reviewer's leg; grade PASS, no tier asserted, with conditions for
  integration (the clause (ii) repair, the clause (v) horizon, L498's
  standing for part (iii), consumer reassessment).
tags: []
sources: []
created: 2026-09-18T02:00:00Z
updated: 2026-09-18T02:00:00Z
---

# Grade of the L115 refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Distinct
from the author and from the reviewer; given only this grading assignment.

- **Report graded:**
  `collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_a9fa24a6a/report.md`
  (reviewer: fresh-context session, Claude Fable 5.1; verdict
  **refuted-as-stated**).
- **Subject:** revision `a9fa24a6a` (`a9fa24a6a4db77c155acdac8bdca4b0df2d4e4dc`),
  `collatz/theory/models_computation/L115_bounded_excess_fragments/`
  (`_index.md` statement and convention block, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `evidence/util/fragments.py`), read from a read-only
  worktree of that revision. The commit resolves; `git status` in that
  checkout is clean; the live checkout's HEAD is the same commit, so the frozen
  and live ledgers coincide at this filing.
- **Grader read set:** `wiki/verification.md` (Independence and the
  assignment; Report contract; Grading and claim standing; Audit checklist;
  Collatz-specific), `wiki/anatomy.md` "Tiers"; the subject files above;
  `statement:`/`status:`/`tier:`/`depends_on:` of L497, L498, L47;
  `collatz/standing.md` rows L47, L115, L497, L498 and its two `stale` rows
  (L302, L303); the report and its `work/` folder (`independent_leg.py`,
  `independent_leg.out`, the five `ctrl*` scratch copies); the `depends_on`
  and citing lines of L495 and L647 (consumers, for the conditions below).
  Nothing under the subject tree or the live checkout was edited.

## Grade: PASS

## (1) Contract check — every required part present

- Subject block: reviewer role and independence facts, full frozen commit,
  repository-relative paths actually read and explicitly not read, exact claim
  scope (parts (i)–(v)) and convention (excess ceiling E vs carry bound C;
  ledger base `g_1 = [1]`, `Shed_E(1) = 0`; shortcut T, m in {3, 5}, b-blind),
  independent code location and rerun line. Present.
- Independence section: separation from authorship, allowed set actually read,
  frozen subject unchanged, two disclosures (in-card prose displayed;
  assignment's `depends_on` summary wrong), no excluded communication or
  search. Present.
- (a) Restatement in the reviewer's words preserving every quantifier
  ("EVERY k >= 1 and EVERY rational num/den > 1"), scope condition and
  convention. Present.
- (b) Checklist verdicts: all seven canonical modes plus the Collatz-specific
  2-adic mode, each with an explicit verdict; all twelve named patterns
  addressed; the two neighbouring disciplines reported. Present, none silent.
- (c) Three weakest steps re-derived (the (ii) upper chain, the share
  collapse, the gate). Present.
- (d) Strongest attack with exact witness (m = 3, L = 512, E = 2,
  num/den = 3, k = 1) and the strongest failed attack. Present.
- (e) Dependency standing read from `collatz/standing.md` at `a9fa24a6a`,
  identical to the live HEAD at filing; L497 tier 1, L498 tier 0, L47 tier 0;
  no stale marks on any of the four rows. Present.
- Attacks (14 listed, including planted controls and harness blind spots),
  numbered findings (1–6), verdict written in full, limitations, independence
  facts. Present.

Verdict words: **refutation-failed** and **refuted-as-stated** are written in
full throughout the report and in this grade.

## (2) Independence check

- Fresh context, no delegation, no messages, no broad search: stated in the
  report and consistent with its content.
- Read set: the frozen subject (claim card, proof, evidence), the contract
  pages, the statement/standing fields of the three cited claims, and the
  standing table. No research, roadmap, door, review or `evidence/verify/`
  material was opened. The full claim card `_index.md` was displayed; its
  Standing and Roadmap prose is committed subject material (the card is the
  claim, and "verifier quotations are claims" makes that prose an audit
  surface), not private advocacy under the exclusion list. The reviewer
  disclosed the exposure and did not use that prose in any attack. One
  overlap is noted: the Standing prose mentions a prior pass that rebuilt the
  block family by factor scan, and the reviewer's attack 3 also uses a factor
  scan. Factor scanning is the natural structurally distinct route for a
  Sturmian block family, the reviewer ran its own computation, and nothing
  else in the report (no L = 1024 probe, no k = 1500/j = 200000 horizons)
  tracks that prose. I find no independence breach.
- Author code: one import of `interval_blocks` used only to compare block
  sets; disclosed. The five planted controls ran on scratch copies (verified:
  each `ctrl*` folder differs from the frozen `evidence/` and holds its own
  `run.out`; the frozen tree is untouched, `__pycache__` is gitignored).
- Nothing in the report could only have come from excluded material.
- Assignment defect (Disclosure 2), resolved: the assignment text said
  `depends_on` is empty; the frozen card lists L497 and L498. The assignment
  named both as cited premises and the reviewer read both rows, so the
  consumed-row list was complete in substance. No coverage was lost.

## (3) Mathematical core — spot-checked, not taken on trust

Rerun of the author evidence from the frozen bytes with the frozen interpreter
(`.venv/bin/python3`, Python 3.12.13): `main.py --quick` exit 0, 20/20 checks,
0.11 s; `main.py` (full) exit 0, 37/37 checks, 1.8 s. Matches the report.

Rerun of the reviewer's `work/independent_leg.py`: exit 0, 48 `[ok]`, 0
`[FAIL]`, output identical to the recorded `independent_leg.out` modulo
timings (my rerun saved as `grader_leg_rerun.out` beside this grade).

Own re-derivation of the two most load-bearing steps (code in
`grader_work/spotcheck.py` beside this grade; exact integer/Fraction
arithmetic; exit 0):

1. **Finding 1, the (ii) upper clause (verdict-bearing).** Hand argument:
   every level matrix has column sums at most 2, so every 512-step truncated
   window product has column sums at most 2^512 < 3^512; hence for num/den = 3
   the hypothesis `maxcol_E den^L < num^L` holds for every E without any
   computation. The conclusion at k = 1 reads `S_E(1) <= (2/3)^512 * 3`, and
   `S_E(1) = 1` (the base word "1") while `3 (2/3)^512 < 1`. So the frozen
   universal statement "for every k >= 1 and rational num/den > 1, ...
   maxcol_E den^L < num^L implies S_E(k) <= (2 den/num)^L (num/den)^k" is
   false; this is a counterexample to the statement, not merely a proof gap.
   Computation confirms: S_2(1) = 1; maxcol_2^(1/512) ~ 1.7473 over the actual
   windows; the conclusion fails at exactly 380 of k in 1..600 (k = 1..380),
   matching the report. The proof's chaining step `(num/den)^(tL) 2^r <=
   (num/den)^k (2 den/num)^L` is equivalent to `(2/q)^r (1/q) <= (2/q)^L` with
   q = num/den, which holds for 1 < q <= 2 (r < L) and fails for q > 2 (at
   r = 0: 1/3 > (2/3)^512). The lower clause has no such gap (for k > L,
   S_E(k) >= mincol^t > q^(k-1-r) >= q^(k-L); for k <= L, S_E(k) >= 1 >=
   q^(k-L)). All sixteen recorded certificate cells have upper rate <= 2, and
   I confirmed the (ii) lower and upper conclusions directly against my own
   S_E(k) at every k <= 1500 for all sixteen cells. So the refutation is
   exact, confined to the quantifier range num/den > 2, and reaches no
   certified instance and not part (iii) (which uses only num/den < 19/10).
2. **Finding 2, the (iii) inputs and L498's standing (tier-bearing).**
   `collatz/standing.md` at `a9fa24a6a` (= live HEAD): L498 proved, tier 0;
   L497 proved, tier 1; neither stale. L115's proof of (iii) needs the upper
   decay `N_3(k)/2^k <= (483/500)^k`, which only L498(b)/(c) supplies (L497's
   own statement says "Lower bound only on this row; the upper bound is
   L498's"). A tier-0 load-bearing citation fails report part (e) for (iii).
   I also re-derived the chain's arithmetic: J1 = 18409 by an own Fraction
   binary search and by the integer form at J1 and J1 - 1; monotonicity via
   19 * 500^2 = 4750000 > 4665780 = 20 * 483^2; the quoted L498 constant
   `65^65 1000^65 < 1932^65 24^24 41^41`; `(1932/1000)/2 <= 483/500`; the
   share-collapse quotient bounded by the statement's expression at
   j = J + 1 and j = 2J for J in {18409, 20000}, E = 6; share base
   10 * 243 / (19 * 128) ~ 0.99918 < 1. All hold. L497's uses (interval-block
   superset for all windows, `N_3(k) >= (19/10)^(k-512)` for all k >= 1)
   match L497(i) and L497(iii) as stated.

Also confirmed: Finding 3 — `main.py` runs the raw-orbit recounts at k <= 14
for m = 3 and k <= 12 for m = 5 (its own output lines and docstring say so;
the string "k <= 16" does not occur in it), while statement (v) says k <= 16
for three rigs; the reviewer's leg runs the statement's horizons and they
hold, so the mismatch is a reproducibility-note defect, not a mathematical
one. Finding 5 — the proof's m = 5 aside "keeps positive mass in the limit"
is not established by any cited row (L497 gives only a rate lower bound
whose density tends to 0); the statement asserts nothing for m = 5
anti-coverage, so it is not load-bearing. Finding 4 is a correct
imprecision note (the extremal phrase is ladder-relative).

L47 reading (the reviewer left it to the grader): the Terras bijection is
consumed by the class-level clause of (i) and the realization clause of (iv).
The reviewer's attack 12 proves it in two lines from m, b odd without any of
L47's other assertions, so under the contract's definitional-material rule it
is admissible for this review. For any future tier-1 filing of a repaired
L115, the proof should carry that derivation itself (or L47 must stand at
tier >= 1), because L115's `_proof.md` currently delegates the bijection to
L47 rather than proving it.

## (4) Verdict warranted

The report meets the full contract, its independence record is sound, and its
verdict **refuted-as-stated** is warranted: the frozen statement's clause (ii)
carries a universally quantified upper implication with an exact,
hand-checkable counterexample (m = 3, L = 512, E = 2, num/den = 3, k = 1).
The report correctly distinguishes this statement defect (with its one-line
repair: quantify the upper clause over 1 < num/den <= 2, or state the bound
as (num/den)^(k-1-r) 2^r) from the parts that survived every attack — (i) in
full, (ii) for 1 < num/den <= 2 including all sixteen certified cells, (iii)
as an argument from its two inputs with J1 = 18409 and the E0 = 12
incompatibility confirmed, (iv) and (v) in full — and separately identifies
that (iii) cannot reach tier 1 while L498 stands at tier 0. Grade **PASS**.

## (5) Tier assertion

**None asserted.** This is a refutation-charge whole-claim review whose
verdict is refuted-as-stated; a PASS grade on such a report confers no tier.
L115 keeps tier 0 (author-recorded). Its status must be corrected to what
the record warrants, not left as an unqualified "proved".

## Conditions for integration

1. Record on the L115 card, citing this grade and the report by path and the
   subject by revision `a9fa24a6a`: clause (ii)'s upper implication is
   **refuted-as-stated** over num/den > 2 with the exact witness (m = 3,
   L = 512, E = 2, num/den = 3, k = 1: hypothesis holds, S_2(1) = 1 >
   3 (2/3)^512); parts (i), (iii) (as an argument from L497 and L498), (iv),
   (v) and the sixteen certified cells survived the commissioned attacks.
   Write both verdict words in full wherever carried.
2. A repaired statement (upper clause quantified over 1 < num/den <= 2, or
   the bound restated as (num/den)^(k-1-r) 2^r with k - 1 = tL + r) and the
   corresponding proof-step correction are a new frozen statement; this
   report does not by itself warrant tier 1 for it. Also fix the (v)
   re-verification horizon (statement k <= 16 vs committed evidence k <= 14
   for m = 3) so that the statement matches the committed evidence or the
   evidence runs the stated horizon, and mark or remove the proof's unproved
   m = 5 aside "keeps positive mass in the limit".
3. Tier 1 for the whole claim remains blocked, independently of the repair,
   until L498 stands at tier >= 1 without a stale mark, or part (iii) is
   restated as explicitly conditional on L498(b). Preferably the repaired
   proof also carries the two-line Terras-bijection derivation so L47 is
   cited as terminology only.
4. Preserve the reviewer's independent leg with the record: copy
   `work/independent_leg.py` and `work/independent_leg.out` (and this grade's
   `grader_work/spotcheck.py`, `grader_leg_rerun.out`) under the claim's
   `evidence/verify/`; the leg's one import of author code is for block-set
   comparison only and is disclosed in the report. The refutation itself
   needs no computation (see (3) step 1), so the scratch location of the leg
   does not affect this grade.
5. Reassess consumers by what they read (`depends_on` and citing sites):
   L495 (tier 1; `depends_on: [L115, L494]`) carries L115's certified bracket
   rows for E in {2, 4, 5, 6, 7, 8, 16} as statement data — all with upper
   rate <= 2, inside the surviving range — so its verification did not rely on
   the refuted quantifier range; record that fragment-survival reading on its
   card and apply the stale rule as the law directs. L647 (tier 0) consumes
   L115(i) only, which survived. `collatz/theory/g2_divergence/_index.md`,
   `collatz/theory/models_computation/_index.md` and L69's card mention L115
   and should be reconciled with the corrected standing prose in the same
   change.
6. Regenerate the ledger and standing table after the card edits
   (`collatz ledger`), then the wiki update and lint on all three roots.
