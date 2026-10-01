---
name: theory/g1_tower/L379_break_rewrite_dissolved/evidence/verify/refutation_review_a9fa24a6a/grade_withheld
title: Grade of the L379 refutation-charge whole-claim review
desc: |
  First grade of the L379 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence
  checks with a ruling on the disclosed exposure, the grader's own
  re-derivations and continued-fraction check, reruns of the author
  evidence and the reviewer's legs; grade WITHHELD on part (e) alone, both
  consumed premises L376 and L328 then reading tier 0, nothing found false,
  with the prospective tier-1 reading and filing conditions.
tags: []
sources: []
created: 2026-09-18T06:10:00Z
updated: 2026-09-18T06:10:00Z
---

# Grade of the L379 refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Distinct
from the author and from the reviewer; given only this grading assignment.

- Report graded: `collatz/theory/g1_tower/L379_break_rewrite_dissolved/evidence/verify/refutation_review_a9fa24a6a/report.md`
- Subject: revision `a9fa24a6a` (`a9fa24a6a4db77c155acdac8bdca4b0df2d4e4dc`),
  paths `collatz/theory/g1_tower/L379_break_rewrite_dissolved/_index.md`
  (statement field and card), `_proof.md`, `break_ledger.md`,
  `evidence/_index.md`, `evidence/main.py`; premises read at their statement
  fields, `collatz/theory/g1_tower/L376_no_u1_return_pw/_index.md` and
  `collatz/theory/g1_tower/L328_rhin87_effective_measure/_index.md`;
  standing rows in `collatz/standing.md`. The commit resolves; the read-only
  checkout stayed clean before and after every rerun; `a9fa24a6a` is also the
  live tip of `main` at grading time, so the frozen and live dependency
  readings coincide.

## Grade: WITHHELD

**Tier asserted: none.** L379 stays at tier 0. Tier 1 is declined at
`a9fa24a6a` because report part (e) is unmet: both consumed premises, L376 and
L328, stand at tier 0 in the live ledger, and they are load-bearing for four
sentences of the statement (the fenced thresholds 80/662 and E2 through L376;
E1 and E3 through L328). Under the report contract a tier-0 load-bearing
citation fails the audit, and the statement presents those kills as
unconditional theorems with a "consuming"/"consumes" parenthetical, which is a
dependency declaration, not an explicit conditional hypothesis; the
explicit-hypothesis exception therefore does not apply. Nothing in the claim
or the report was found false, so the grade is WITHHELD rather than FAIL.

## Contract check

Every required part is present and identifiable: subject block with role,
independence facts, frozen revision, repository-relative paths and the exact
claim scope and convention; an independence section; (a) restatement;
(b) item-by-item checklist verdicts covering all seven canonical modes, the
Collatz-specific 2-adic conjugacy item, every named pattern and the two
neighboring disciplines; (c) three weakest steps re-derived; (d) strongest
attack; (e) dependency standing with the reading used; a numbered attack list
(15 attacks); numbered findings (7); a verdict spelled in full
(refutation-failed; refuted-as-stated named as the opposite); limitations;
independence facts. The reviewer asserts no tier and did not grade.

The restatement was re-mapped against the statement field: the anchor and
hop-boundary conventions, the chain quantities, THEOREM U's identity, half-open
window and equality-iff-tight, A-dagger, S-dagger with each consequence and the
pinning hypothesis x_min >= W/ln2, K-dagger with the finite census and its
range, L-dagger's exactly-one-odd-class conclusion, R-dagger's one-sided
budget, the fenced thresholds with their criterion, E1 "for every D, no fence",
E2, E3, and the closing scope sentence are all preserved with their
quantifiers. No quantifier was widened or dropped.

One record defect, not a contract void: the subject block names
`indep_run1_output.txt` as the captured output of `indep.py`, but that
file predates the final script (it shows a FAIL on the duty-ratio line from a
since-fixed bug in the reviewer's own g(L3) computation and an abnormal exit
144). The final `indep.py`, rerun here from a copy, exits 0 with no FAIL. The
captured output must be regenerated before any filing (see conditions).

## Independence check

The reviewer discloses fresh context, no messages, no delegation, and an
allowed set of statement fields, the L379 proof, ledger page and evidence,
the two premise statement fields, the standing rows and the two law pages. The
one disclosed exposure is the whole L379 card (Significance, Doors, Current
standing, Roadmap). I resolve it as no breach: the card is the claim's own
committed page and part of the frozen subject, its standing prose is what the
checklist item "verifier quotations are claims" requires a reviewer to read,
it records that no independent report or grade is retained, and it carries no
mathematics beyond the statement. Nothing in the report could only have come
from excluded material: Finding 1 follows from the L376 statement field alone
(the reviewer does not know that L376's `_proof.md` states the measure as
LEMMA PW, which is consistent with having read only the statement field), and
the continued-fraction certificate, the uncapped census and the planted-defect
controls are the reviewer's own work.

## Mathematical check

I did not take the verdict on trust. Checks performed by a route different
from both the author's and the reviewer's where a route exists:

1. **THEOREM U (the base of every dagger).** Re-derived by hand: from
   x' = (3^d m - 1)/2^v and x' + 1 = 2^{d'} m', the identity
   m' 2^{d'+v} = 3^d m + (2^v - 1); with t = (2^v - 1)/(3^d m) and
   3^d m = 2^v x' + 1, t >= 1/(2x'+1) iff (2^v - 2)(x' + 1) >= 0 (equality iff
   v = 1) and t < 1/x' iff -x' < 1. Confirmed by raw-map simulation (odd steps
   counted until an even value, halvings until odd) on 3000 random anchors up
   to 2^220 on both lanes, identity, window and equality case exact.
2. **The Diophantine/Archimedean pinch (C-dagger, C1-dagger/E2, E1).**
   Re-derived: on a return 0 < A - D L3 = log2 P; with A/D = p/q in lowest
   terms, q <= D, the fenced measure gives log2 P > 1/(57 D) for D <= 10^100
   and the L328 measure gives log2 P > 1/(360 D^{13.3}) for every D; the
   window gives log2 P < W/(x_min ln2) <= D/(delta (2^delta - 1) ln2) under a
   depth floor delta. Threshold minima recomputed with an exact ln2 bracket
   from the series sum 1/(k 2^k) (the author and reviewer both used atanh
   series): 80/79, 120/119, 199/198, 331/330, 662/661 and the tight 51/418 are
   criterion-exact. E1b 9*511*ln2 = 3187.78 > 360 and E3's 6*729*ln2 = 3031.83
   > 360 exact; the E1 kill inequality holds at the minimal hypothesis depth
   on a grid including the off-grid D = 7^20 (10th-power exact).
3. **The consumed fenced measure.** Independently of the reviewer's exact
   rational enclosure, the continued fraction of log2 3 was computed at 700
   decimal digits: a_0..a_14 = 1,1,1,2,2,3,1,5,2,23,2,2,1,1,55; q_13 =
   190537; max over k <= 216 of 1/(q_k |q_k L3 - p_k|) = 56.3944 at k = 13;
   q_217 has 107 digits and exceeds 10^100; the first partial quotient above
   55 is a_218 = 100. So kappa = 57 holds for all 1 <= q <= q_217 - 1 and 56
   fails at q_13, matching the reviewer, the L379 proof's Section 0 and L376.
4. **K-dagger census.** My own raw-map implementation, no hop cap, return
   test before the depth test, all x_0 = 3 (mod 4) below 2*10^6: exactly
   {3, 23, 39, 5631} with (W, D, X, spike) = (1,2,2,-1), (1,3,3,-2),
   (2,5,2,-1), (8,29,14,-5); longest all-deep run 17 hops, so the author's
   200-hop cap hid nothing; every witness pays (d_W - d_0) + X > D(L3 - 3/2)
   against the upper L3 bracket.
5. **S-dagger ledger constants.** 3^50 > 2^79 gives 2 L3 - 3 > 4/25 and
   L3 - 3/2 > 2/25 exactly; 3^12 > 2^19 gives 1/(L3 - 1) < 12/7; trivial cycle
   A = 2, P = 4/3 = 1 + 1/(2*1 + 1), the tight equality case.
6. **Finding 3.** g(L) = (12L - 19)/(6L - 6) has g(84/53) = 1/186 exactly and
   derivative numerator 42 > 0, so 3^53 > 2^84 alone gives the duty ratio
   > 1/186, and 3^2226 > 2^3528 is its 42nd power (3528/2226 = 84/53); the
   proof's "W/187" remark is wrong as the reviewer says; 1/g(L3) lies in
   (179.47, 179.58).
7. **Reruns.** `evidence/main.py` from the frozen bytes: 17/17 checks, exit 0,
   1.1 s; the reviewer's final `indep.py`, `cf_exact.py` and `indep_fh.py`
   (copies in scratch, standard library only, Python 3.13): all pass, exit 0.

Every displayed identity, inequality, constant and finite list I checked
holds. The verdict refutation-failed is warranted for the mathematics of the
frozen statement and proof. The reviewer's Findings 1-7 are accurate; none is
a counterexample or an unproved load-bearing step. On Finding 1, L376's
`_proof.md` (outside the reviewer's read set) does state and prove the
consumed clause as LEMMA PW (kappa = 2 + max a_j for q < q_K, kappa = 57 for
q < q_217), so the defect is citation precision: the L379 proof cites L376's
claim for a clause that lives in L376's proof, not in its statement field.

## Dependency standing at grading

| id | status | tier | stale | load-bearing for |
| --- | --- | --- | --- | --- |
| L376 | proved | 0 | no | fenced thresholds 80/662, C-dagger, C1-dagger, E2 |
| L328 | proved | 0 | no | E1, E3 (and L376's own far clause) |

THEOREM U, A-dagger, S-dagger, K-dagger with its census, L-dagger and
R-dagger consume nothing beyond elementary arithmetic. Because tiers attach to
the claim as a whole and the four dependent sentences are part of the
statement, no partial tier is asserted.

## Conditions

1. **Prospective tier-1 reading.** This report needs no repeat if the subject
   is unchanged. When L328 and then L376 (which depends on L328) stand at
   tier >= 1 with no stale mark in the live ledger, and
   `git diff a9fa24a6a HEAD -- collatz/theory/g1_tower/L379_break_rewrite_dissolved`
   is empty, a grader distinct from author and reviewer may re-apply (e)
   under the then-current standing; with (e) met, this report's
   refutation-failed verdict and this grade's mathematical check warrant the
   tier-1 acceptance under the tier law. Promotion order: L328, L376, L379,
   recorded on all three cards.
2. **Finding 1 repair before that acceptance.** Either L376's statement field
   exposes LEMMA PW's inequality (|L3 - p/q| > 1/(57 q^2) for all p and
   1 <= q <= q_217 - 1) so the cited claim asserts the consumed clause, or
   the reviewer's exact continued-fraction certificate is filed under L379's
   `evidence/verify/` as the independent proof of that clause. Editing L379's
   `_proof.md` Section 0 instead changes the frozen bytes and needs a fresh
   assessment of the changed section.
3. **Filing.** File the reviewer's `indep.py`, `cf_exact.py`, `indep_fh.py`
   and the five planted-defect controls under
   `collatz/theory/g1_tower/L379_break_rewrite_dissolved/evidence/verify/`
   with the report and this grade, with rerun instructions; regenerate the
   captured output from the final `indep.py` and do not file
   `indep_run1_output.txt` as it stands. The record identifies the subject by
   `a9fa24a6a` and paths only, with no byte hashes and no seat, session or
   harness names.
4. **Non-blocking author repairs** the integrator should reconcile: Finding 3
   (proof Section 3(d) "W/187" remark is wrong, should read W/186; evidence
   check 4 label "via 3^2226 > 2^3528" overstates), Finding 4 (assert the
   census cap was never reached), Finding 5 (exclude the twin pole x' = 1 on
   the statement surface), Finding 6 (W >= 1 for C > 0). None affects the
   verdict.
5. The card's standing prose stays at "proved, tier 0" and may cite this
   report and grade by path as a refutation-failed review whose tier-1
   acceptance is withheld on dependency standing.
