---
name: theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/grade
title: Grade of the L325 refutation-charge whole-claim review
desc: |
  Grade of the L325 refutation-charge whole-claim review as of 2026-09-18 by
  a separately spawned fresh-context session (Claude Fable 5.1):
  contract and independence checks against the frozen bytes, hand
  re-derivations of the (c)(1)<=>(2) constants and of (e), reruns of the
  author evidence and of both reviewer legs, and the grader's own
  spot-check; grade PASS, verdict refutation-failed confirmed, tier 1
  accepted with filing conditions, tier 2 declined.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# Grade of the L325 refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Distinct
from the author and from the reviewer; given only this grading assignment.

- Report graded: `report.md`, filed beside this grade in
  `collatz/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/`
- Subject: L325 as of 2026-09-18, read in a read-only worktree of the
  repository as it stood on that date, with a clean tree.
  Paths: `collatz/theory/g2_divergence/div/L325_divclose_equivalence_package/`
  `_index.md` (statement field, Conventions and Scope paragraphs), `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`; `collatz/standing.md` row L325;
  required input `tools/` at the same commit.
- Review kind: refutation-charge whole-claim review (not a Lean fidelity
  audit). Reviewer's verdict: **refutation-failed**.

## Grade: PASS

## Tier asserted: 1

Under `wiki/verification.md` ("Independence and the assignment": a PASS grade
on a refutation-charge whole-claim review whose verdict is refutation-failed
is the tier-1 acceptance), this PASS is the acceptance of L325 at tier 1. The
card records the tier citing this grade and asserts none of its own.

Tier 2 is declined: this review is not a whole-statement fidelity audit of the
Lean declaration `Collatz.L325.claim`; the reviewer did not read the Lean tree
and says so. The kernel proof does not lift the card above tier 1 until an
independent fidelity audit is graded and the non-author clean-checkout Lean
gate is run at that promotion.

## (1) Contract check

Every required part is present and identifiable in the report:

- Subject block: reviewer role and independence facts, model, frozen revision
  (short and full id), repository-relative paths, exact claim scope and
  convention, independent code location and rerun instructions. Present.
- Independence section: separation from authorship, allowed material actually
  read, frozen subject unchanged (commit resolves; `_proof.md` and `main.py`
  diffed against `git show`), no excluded communication or search exposure.
  Present.
- (a) Restatement in the reviewer's own words preserving quantifiers, the
  hypothesis status of (e), and the (d)-skip convention. Present.
- (b) Checklist verdicts: an explicit verdict on each of the seven canonical
  failure modes, on all twelve named patterns, on the Collatz-specific 2-adic
  conjugacy item, and on the two neighboring disciplines. No silence. Present.
- Attacks: twelve attacks with outcomes, including an evidence rerun in both
  modes and eight planted controls on the author harness. Present.
- (c) Weakest steps: three re-derived. Present.
- (d) Strongest attack, and why it failed, with the second-strongest. Present.
- (e) Dependencies: consumed-row list derived from the frozen statement,
  Conventions, Scope and proof (empty; `depends_on: []` agrees), mention
  classification for L92, L326, L683, L63, and the standing reading used.
  Present.
- Numbered findings (six), Verdict (spelled in full), Limitations,
  Independence facts. Present.

Contract met.

## (2) Independence check

- Read set: the report discloses reading only the extraction folder
  (`statement.md`, `_proof.md`, `evidence/_index.md`, `evidence/main.py`,
  `standing_rows.md`, `PREPARER_NOTE.md`), `tools/` as of 2026-09-18 (a
  required input: `main.py` imports `Checker`, `evidence_parser`, `syr_step`
  from it), and the law pages `wiki/verification.md` and `wiki/anatomy.md`
  "Tiers". No card, ledger, research page, `evidence/verify/` folder, review
  or grade opened; no tree search; no messages received; nothing delegated.
  Consistent with the allowed set.
- Extraction fidelity (checked by me against the frozen paths as they stood on
  2026-09-18): `_proof.md` and `evidence/main.py` byte-identical;
  `evidence/_index.md` identical except the omitted `evidence/verify/` link
  paragraph, as the preparer note says; the statement field identical to the
  card's front matter and (whitespace-normalized) to the ledger row; the
  Conventions and Scope paragraphs identical to the card's except exactly three
  parenthetical tier remarks about other claims replaced by `[...]` ("tier 0,
  author-recorded" on L63; "(tier 2)" on L683; "(tier 0)" on L325(e)), as the
  preparer note discloses. The subject the reviewer read is the frozen subject
  under the law's cut, with no standing, status, history or roadmap text.
- Content test: every claim id, name and fact in the report (L92, L326, L683,
  L63, `Collatz.L325.claim`, the existence of an `evidence/verify/` folder) is
  present in the extraction or the preparer note. The reviewer's log-enclosure
  attack (alternating-series partial sums for ln(1+t), exact rationals) is a
  natural attack from the checklist's "own units" item and differs in method
  from the retained reviewer leg described on the card (enclosures of e^q),
  which the reviewer did not read. Nothing in the report could only have come
  from excluded material; no attack's direction follows excluded text.
- No exposure occurred, so no materiality ruling is needed.

Independence met.

## (3) Mathematical check

I did not take the verdict on trust. Re-derivations of the two most
load-bearing steps, in my own words:

1. **(c)(1) <=> (2) with constants 3 and 18/5.** Put t_j = 1/(3x_j), so
   0 < t_j <= 1/3 and sum_{j<p} 1/x_j = 3 sum_{j<p} t_j. Upper: ln(1+t) <= t
   (concavity, tangent at 0). Lower: f(t) = ln(1+t) - t + t^2/2 has f(0) = 0 and
   f'(t) = 1/(1+t) - 1 + t = t^2/(1+t) >= 0, so ln(1+t) >= t - t^2/2; and
   t - t^2/2 - (5/6)t = t(1-3t)/6 >= 0 for 0 <= t <= 1/3. Hence
   (5/6) t_j <= ln(1+t_j) <= t_j; summing over j < p and multiplying by 3 gives
   3 ln P_p <= sum_{j<p} 1/x_j <= (18/5) ln P_p. Both sides are nondecreasing in
   p, so the limits are finite together. Sound. The pointwise supremum of
   3t/ln(1+t) on (0, 1/3] is 1/ln(4/3) = 3.476... < 3.6 (checked to 50 digits,
   with t/ln(1+t) increasing on a grid), so 18/5 is valid and not sharp; the
   statement claims "exact two-sided constants", not sharpness. I agree with the
   reviewer's reading (Finding 4).
2. **(e) floor => finitely many W-tame times.** From T-time s_0 to k with
   N = k - s_0 steps and O_k odd steps: an even step multiplies by 1/2, an odd
   step at value x multiplies by 3(1 + 1/(3x))/2, so
   x_k 2^N = x_{s_0} 3^{O_k} P_win, with P_win the product of (1 + 1/(3x)) over
   the window's odd values (hand instance: x = 3, T(3) = 5, N = O = 1,
   3 * 3 * 10/9 = 10 = 5 * 2). If 3^{O_k} <= 2^{N+W} then
   x_k <= x_{s_0} 2^W P_win <= x_{s_0} 2^W P_inf. On a divergent orbit the odd
   points are pairwise distinct by (a), so (c) applies and the floor on this
   orbit gives P_inf < infinity. Values at distinct tame times are distinct
   (by (a)) positive integers below one fixed bound, so there are finitely many.
   The proof uses the floor only on the orbit at hand, so the per-orbit
   implication is proved and the stated global form is a weakening of it; the
   written "Contrapositive" sentence is the contrapositive of the per-orbit
   form and is proved. I agree with the reviewer's Finding 2 (label loose,
   sentence true).

Also checked: (a) pigeonhole (finite liminf gives a repeat, determinism gives
eventual periodicity, hence boundedness) and the contrapositive for distinct
values, under either reading of x_k; (b) 2^{v} x_j = 3x_{j-1} + 1 == 1 (mod 3)
and 2 == -1 (mod 3), so x_j == (-1)^{v_{j-1}} (mod 3), never 0 for j >= 1.

Evidence and code reruns (system `python3` 3.13.12, `tools` resolved to the
worktree of the repository as it stood on 2026-09-18,
`PYTHONDONTWRITEBYTECODE=1`):

- Frozen `evidence/main.py` from the extraction folder: `--quick` exit 0, 8/8
  checks, 0.23 s; full exit 0, 8/8 checks, 1.02 s. Matches the report and the
  docstring's timings.
- Reviewer's `independent_checks.py`: exit 0, 12/12, 3.05 s; observed
  S_p/ln P_p within [3.000000, 3.070878], as reported.
- Reviewer's `planted_control.py`, run from a copy in my own scratch
  folder: all eight plants exit 1 with the expected leg failing, as reported.
- My own spot-check script (`grader_spotcheck.py`, filed beside this grade,
  independent of both author and reviewer code, seeds neither used): mod-3
  congruence on odd seeds 300001..340001 and on assorted seeds up to 10^24
  scale; (I1)/(I2) exact and the (c) constants on five fresh orbits; the
  window ledger and tame bound on four fresh T-trajectories (11,418 tame
  instances at W in {-2, 0, 3}); the prefix dyadic bracket. All pass.

Findings assessed:

- Finding 1 (strict "<" in the dyadic bracket for full sums): a real,
  minor statement-surface overstatement. The proof's strictness argument
  covers finite prefixes and convergent series (termwise strict with positive
  differences); when sum_j 1/x_j = infinity both members are +infinity and "<"
  fails. It is not load-bearing: (1) <=> (5) and the contrapositive of (e) use
  only the non-strict two-sided bracket. No witness is exhibitable (it would be
  a divergent orbit with infinite reciprocal sum, whose existence is open). As a
  non-blind grader I add that L683 as of 2026-09-18 (status proved, tier 2, no
  `standing: stale` mark) asserts exactly that no such orbit exists, so the
  strict display is not even conjecturally false given the live ledger; the
  proof of L325 nonetheless does not consume L683, and the display's own
  justification stops at convergent series. The verdict refutation-failed is
  warranted with this finding filed; a "proof defective" verdict would apply
  only if the defect defeated a load-bearing step, which it does not.
- Finding 5 (Scope paragraph's composition sentence with L683): resolved by me
  as grader. L683's frozen statement is precisely the floor hypothesis of (e)
  ("Every divergent positive T-orbit has convergent reciprocal sum over its odd
  points"), on the same map convention, status proved, tier 2 as of 2026-09-18.
  The sentence is consistent with the ledger; it is not part of L325's
  statement field and L683 is not a consumed row of L325.
- Findings 2, 3, 4, 6: informational; I concur with each.

Dependency standing at filing: consumed rows empty; the card's front matter
reads `depends_on: []`. The main checkout held the repository as it stood on
2026-09-18, so the live ledger at this grade is the frozen ledger; no pending
reading exists. L325's own row: proved, tier 0, `Collatz.L325.claim`.

## (4) Verdict on the grade

PASS. The report meets the contract; the reviewer's independence facts are
consistent with the extraction and pass the content test; the verdict
refutation-failed is warranted by my re-derivations, the reruns and the
assessment of every finding.

## (5) Conditions and notes for filing

1. The card records the reviewer and this grader by role and model only, cites
   the frozen subject (2026-09-18 and the paths above), the report and this
   grade, and writes the verdict word refutation-failed in full. The card
   asserts no tier of its own; tier 1 is recorded citing this grade.
2. Retain the reviewer's independent checks (`independent_checks.py` and
   `planted_control.py`, which the report cites at scratch paths) with the
   report under `evidence/verify/`, so the durable record carries the reviewer's
   runnable legs; the verdict rests on re-derivation and does not depend on
   this retention.
3. Disclose Finding 1 in the card's Standing paragraph. If the integrator
   repairs the display (write the bracket for prefix sums `sum_{p<P}` like its
   neighbours, or weaken "<" to "<="), the standing line must say the current
   text differs from the reviewed text by that repair; the acceptance is of the
   frozen bytes as of 2026-09-18.
4. No exposure ruling is required; none occurred.
5. Tier 2 remains unwarranted until an independent whole-statement fidelity
   audit of `Collatz.L325.claim` is graded and the non-author clean-checkout Lean
   gate is run at that promotion.
