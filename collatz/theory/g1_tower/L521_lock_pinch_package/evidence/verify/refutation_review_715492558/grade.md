---
name: theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/grade
title: 'Grade of the L521 refutation-charge whole-claim review at 715492558'
desc: |
  Grade of the L521 refutation-charge whole-claim review at 715492558 by
  a separately spawned fresh-context session (Claude Fable 5.1): contract
  and independence checks with the content test, extraction fidelity,
  the load-bearing steps re-derived by hand and by the grader's own
  exact-arithmetic program, reruns of the author evidence, the reviewer's
  code and the planted controls; grade PASS, verdict refutation-failed
  accepted, tier 1 asserted with filing conditions.
tags: []
sources: []
created: 2026-09-18T23:30:00Z
updated: 2026-09-18T23:30:00Z
---

# Grade of the L521 refutation-charge whole-claim review at 715492558

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Not the
author, not the reviewer; given only this grading assignment.

- **Report graded:** `report.md` in this folder
  (`collatz/theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/`;
  at grading time the reviewer's scratch copy, since filed here with the
  path maintenance the record page discloses). Reviewer code read and
  rerun: `attacks.py`, `swap_search.py`, and the ten `planted_*.py` copies
  (in the reviewer's scratch `work/` folder at grading time; filed here,
  the planted copies as `planted/<name>.patch`).
- **Subject:** L521 (the lock pinch package) frozen at revision `715492558`
  (full object id `7154925586b017329fe7fa3012c1be9f63845c3d`), read in a
  read-only worktree at that revision, which resolves to that commit with
  a clean status. Paths:
  `collatz/theory/g1_tower/L521_lock_pinch_package/_index.md` (statement
  field, `depends_on: [L29, L63]`), `.../_proof.md`, `.../evidence/_index.md`,
  `.../evidence/main.py`; premises
  `collatz/theory/wall/foundations/L29_divergence_dichotomy/_index.md` and
  `collatz/theory/wall/drift/L63_quantified_drift_floor/_index.md` (statement
  fields); `collatz/standing.md` rows for L29 and L63.
- **Review type:** refutation-charge whole-claim review (not a fidelity
  audit; L521 has no Lean declaration).
- **Reviewer's verdict:** refutation-failed.

## Grade: PASS

The report meets the contract in every part, its independence record is
clean under the content test, and its verdict is warranted by what I checked
myself: every display of the frozen statement re-derives, the evidence
reruns green in both modes with its frozen counts, and no finding is a
counterexample to a stated display or a gap in a load-bearing step.

## Tier: 1 asserted

Under the tier law (`wiki/anatomy.md` 'Tiers') and the verification contract
(`wiki/verification.md`, 'Independence and the assignment'), a PASS grade on
a refutation-charge whole-claim review whose verdict is refutation-failed is
the tier-1 acceptance. This grade is that acceptance for the statement bytes
of L521 at `715492558`. The card records tier 1 citing this grade and asserts
none of its own. Conditions are listed at the end.

## 1. Contract check

Every required part is present under an identifiable heading:

| part | present | note |
|---|---|---|
| subject block: reviewer role and independence facts | yes | role and model only; no person, seat or session name |
| subject block: frozen revision and repository-relative paths | yes | full and short commit; the four claim paths, two premise paths, standing rows |
| subject block: exact claim scope and convention | yes | q = 3, T, v, L3, windows, O, eta~_N, C_s, D3, pd, Phi_pd |
| subject block: independent reasoning, code location, rerun instructions | yes | `attacks.py`, `swap_search.py`, planted copies; author rerun line with both modes, interpreter and the undeclared `typer` dependency |
| independence section | yes | read set, delegation, messages, frozen-subject check, exposure, writes |
| (a) restatement | yes | LOCK, IDENTITY, (a)-(e), [d1], [d2], necessity witness, NOT-claimed block, map bracket; quantifiers and the anchored-window fence preserved |
| (b) checklist verdicts | yes | all 7 canonical modes, all 12 named patterns, the Collatz-specific 2-adic item, and the two neighbouring disciplines, each with an explicit verdict or "inapplicable" |
| (c) weakest steps | yes | three re-derived: Route 1 with the C-to-T transfer, Route 2's transfer back, the (d) drop bound |
| (d) strongest attack | yes | adversarial windows on (d) and (e); why it failed |
| (e) dependencies | yes | L29(i), L63(ii); frozen reading stated; live check handed to the grader |
| numbered findings | yes | 10, each with severity and load-bearing status |
| verdict | yes | spelled in full |
| limitations | yes | |
| independence facts | yes | separate closing section |

The report also names the author's rerun line verbatim with both modes'
exit code, check count, runtime and frozen counts, as the
reproducibility-notes pattern requires. Nothing is missing; the contract is
met.

## 2. Independence check

- **Disclosed read set:** the seven extraction files, `wiki/verification.md`
  (whole), `wiki/anatomy.md` 'Tiers', `tools/core/harness.py` and the import
  lines of `tools/__init__.py`. The `tools` read is what the evidence
  imports (`from tools import Checker, evidence_parser`); the evidence cannot
  be rerun without it, so it is inside the commissioned set. No delegation,
  no messages, no tree search; only `git rev-parse`/`git status` in the
  worktree, an `ls`/`grep` in `tools/`, and the evidence reruns.
- **Extraction fidelity (checked by me):** the extraction's `_proof.md` and
  `evidence/main.py` are byte-identical to the frozen files at `715492558`
  (`diff` empty); the extraction's statement body is identical to the card's
  `statement:` field (diff empty after removing the YAML indent); the
  extraction's `evidence/_index.md` carries the standard cut, with the
  `verify/` sentence recounting the earlier review removed (0 occurrences of
  `verify` in the extraction copy, 1 in the frozen file); the standing rows
  match `collatz/standing.md` at `715492558`. The reviewer's `planted_base.py`
  is byte-identical to the frozen `main.py`, and each `planted_*.py` differs
  from it at exactly the planted line(s) the report describes.
- **Content test:** I compared the report against the excluded material I can
  see and the reviewer could not: the card's Standing and Roadmap text and
  the filed prior-cycle record `evidence/verify/refutation_review_4b32b39b7/`.
  Five of the ten findings (LP0 label, (e) glosses, (c) vocabulary, LP4 is
  data) coincide in substance with items the prior cycle left on the
  Roadmap, but each is read directly off the extraction (the label mismatch
  is in `main.py` lines 12-14 and 190-196; LP4 labels itself `DATA`; the
  undefined terms are in the statement), and the reviewer's witnesses differ
  from the prior cycle's (x_s = 2, N = 1 against the forcing sentence, where
  the prior cycle used 14 -> 7; x_s = 1, N = 4000 for the at-scale
  comparison, which the prior cycle did not compute). Five findings are new
  (the LP5 docstring swap, the [d2] gloss, Route 2's anchor wording, the
  unused pd-endpoint hypothesis, the capped anchored leg). Nothing in the
  report could only have come from excluded material, and the attack
  directions (random windows through the trivial cycle, forward D3 with a
  certified stop, the exhaustive swap search) are not the prior cycle's. No
  exposure occurred and none is disclosed. The review qualifies as
  independent.
- **Frozen subject unchanged:** the worktree resolves `715492558` clean; the
  subject and premise paths are unchanged between `715492558` and the live
  main-checkout HEAD `0a8196263` (`git diff --stat` empty on all of them,
  `tools/` and both law pages).

## 3. Mathematical check

I did not take the verdict on trust. Re-derived by hand:

- **IDENTITY.** Per-step ratio (3x_j + 1)/(2 x_j) at odd steps, 1/2 at even
  steps; multiply over the window and clear denominators with
  2^N 3^O prod x_j. Exact.
- **(a).** From the identity with x_{s+N} >= 1: 2^N <= x_s 3^O prod(1 +
  1/(3 x_j)) <= x_s ((3B+1)/B)^O; logs give O/N >= delta*_B (1 - log2 x_s/N);
  (3B+1)/B > 3 gives delta*_B < 1/L3 strictly; (3B+1)/B decreases to 3 gives
  eps_B -> 0. O = 0 reads 2^N <= x_s, true for an all-halving window.
- **(b) Route 1 (most load-bearing step).** Dip: O L3 <= N - eps L3 N;
  identity with x_{s+N} >= 1: O L3 >= N - log2 x_s - eta~_N; hence
  eps L3 N <= log2 x_s + eta~_N. The C-to-T transfer: an odd T-step is an
  odd C-step at the same value followed by one halving, an even T-step is
  one halving, so the first N + O C-steps from n_0 = x_s have k_p = O odd
  steps whose values are exactly the window's odd points, e_p = N, and
  P_p = 2^{eta~_N}. A divergent T-orbit makes the C-orbit from x_s unbounded
  (its values contain the T-values), so L29(i) gives pairwise distinct
  values and L63(ii) applies: eta~_N ln 2 <= 1/2 + (1/6) ln O <= 1/2 +
  (1/6) ln N. Then eps L3 N <= log2 x_s + O(log N) bounds N. Holds.
- **(b) Route 2 and the transfer back.** eps > eps_B makes
  (1/L3 - eps) log2((3B+1)/B) < 1, so (a) from the shifted anchor s' bounds
  N' by log2 x_{s'} over that gap. A dip from s of length m + N' has
  O <= (1/L3 - eps)(m + N') and its tail has O' <= O, so
  O'/N' <= (1/L3 - eps)(1 + m/N') <= 1/L3 - eps' once
  N' >= (1/L3 - eps) m/(eps - eps'), with eps_B < eps' < eps; the display at
  eps' bounds N', and shorter dips are finitely many. Holds.
- **(d) (second most load-bearing step).** Funding x_k^24 2^{15 v_k} >=
  x_s^24 2^{15 v_s} and LOCK 2^{15 v_k} <= (x_k + 1)^15 give the 39-pinch;
  log2 x_k <= log2(x_k + 1) gives 39 log2(x_k + 1) >= 24 R_M(x_s). Drop:
  24 Delta + 15 Delta v >= 0 and Delta v <= Delta + C_s (LOCK,
  x_k + 1 <= 2 x_k) give 39 Delta >= -15 C_s with no case split. Exact
  integer form b^13 2^5 >= a^8 2^{5 v(a)}, equality only at a = b = 1.
  [d1] follows from minimality (a nonempty set of positive integers has a
  minimum). [d2] chains the drop bound with the identity's log form. Holds.
- **(e).** 2^{v_end} <= x_{s+N} + 1 <= 2 x_{s+N} multiplied into the
  identity; log form with O <= N; 3^3 < 2^5 is L3 < 5/3. Holds. The
  forcing sentence in its "sustained" reading: Delta v >= rho N along the
  growth gives O/N >= (1 + rho)/L3 - (C_s + eta~_N)/(N L3); unbounded depth
  forces unbounded value (LOCK), hence divergence (L29(i)), hence
  eta~_N = O(log N) (L63(ii)); so liminf O/N >= (1 + rho)/L3 along the
  growth. The hypothesis the o(1) needs is supplied by the growth
  hypothesis itself; the proof should say so (reviewer Finding 3).
- **Map bracket.** T^k x + 1 <= (3/2)^k (x + 1), so 3 v(T^k x) - 2k <=
  3 log2(x + 1) + (3 L3 - 5) k with 3 L3 - 5 < 0: the maximum is attained.
  This also validates the evidence's `d3_profile` upper seed and the
  reviewer's forward stop rule.
- **Reviewer Finding 1 confirmed by derivation.** 372/123 = 124/41, so
  372^24 < 2^39 123^24 iff log2(124/41) < 13/8 iff delta*_41 > 8/13; the
  labelled fact delta*_41 < 1/L3 is 124 > 123. The label is wrong; the
  statement never cites this certificate.
- **Reviewer Finding 2 confirmed by proof.** On a funded pair the LHS-swap
  inequality k^15 (k+1)^24 >= s^24 2^{15 v_s} and the both-sides-swap
  inequality k^15 (k+1)^24 >= s^15 2^{24 v_s} always hold: for k >= s by the
  LOCK at s, for k < s from funding plus v_k <= log2(k+1). Only the RHS swap
  k^24 (k+1)^15 >= s^15 2^{24 v_s} fails, and at s = k = 2^t - 1 it reads
  s^9 >= 2^{9t}, false. The docstring's failing input is a failing input in
  one of its three readings only.

Ran (all under `PYTHONDONTWRITEBYTECODE=1`, `PYTHONPATH` at the worktree,
Python 3.13.12; nothing written under the worktree or the repository):

- **Author evidence, both modes,** from a scratch copy of the frozen
  `main.py`: `--quick` exit 0, `ALL CHECKS PASS (9 checks)`, 4.96 s; full
  exit 0, 9 checks, 5.48 s, LP5 17362/45514/6458, LP3 20325, LP6 30000,
  LP7 420. The docstring's "~5 s in both modes" and the frozen counts hold.
- **Reviewer's `attacks.py`:** exit 0, no reviewer check failed; the
  report's numbers reproduce (10,300 random windows; 7,142 funded / 9,338
  unfunded; 158 of 200 control breaks; 1,972 D3 agreements; witness O = 128,
  first index of 1 at 117, density 0.50015 at N = 20000; (e)/N = 0.7925 from
  x_s = 1 at N = 4000).
- **Reviewer's `swap_search.py`:** 4,498,500 funded pairs, both-swap 0
  failures, RHS-swap 11 failures (s = k = 1, 3, 7, ...), LHS-swap 0
  failures; 8,571 unfunded pairs below 300 violate the pinch. 14.5 s.
- **Planted controls, quick mode:** `planted_base` passes; `planted_identity`
  fails LP2 and LP6; `planted_lp3b` fails LP3; `planted_lp4` fails LP4;
  `planted_lp6` fails LP6; `planted_lp7` fails LP7; `planted_unfunded` fails
  LP5 (16013 of 16013 "funded"); `planted_swap_rhs` fails LP5;
  `planted_swap` (LHS) and `planted_swap_both` pass. Exactly as reported.
- **Grader's own program** `grader_check.py` (filed beside this grade; at
  grading time kept in a `grader_work/` folder beside it; exact arithmetic;
  routes differ from both the author's and the reviewer's): G1 runs the
  charter map C itself on 300 random windows up to 2^50 and confirms
  C^{N+O}(x_s) = x_{s+N}, that the odd C-steps are the odd T-points in
  order, e_p = N, and that L63(i)'s identity is the IDENTITY as exact
  rationals; G2 checks Route 1's display as the integer inequality
  3^{pN} prod(3 x_j)^q <= x_s^q prod(3 x_j + 1)^q on 3,311 actual dip
  prefixes of five orbits at eps = 1/10, 1/16, 1/100; G3 checks the (d)
  chain link by link (LOCK at the endpoint, 39-pinch, R_M floor as
  (b+1)^39 >= a^24 2^{15 v_a}, Delta v <= Delta + C_s, drop bound as
  b^39 2^15 >= a^24 2^{15 v_a}) on 10,018 funded pairs among 20,000 random
  pairs up to 2^60 plus the engineered 2^t - 1 pairs; G4 confirms the swap
  analysis of Finding 2 on the same pairs and the RHS-swap failure at
  2^t - 1 for t = 1..39; G5 recounts the necessity witness through the
  C-orbit (O = 128, min odd 1, exact dip certificate); G6 checks Route 2's
  display on the orbit of 27's >= 3 prefix at eps = 1/10, B = 3. Exit 0, no
  grader check failed.

**Findings against the verdict.** Findings 1 and 2 are evidence-label
defects; the statement cites neither. Findings 3, 4 and 5 concern
asymptotic glosses ("+ o(1)", "strictly tighter at scale", "sustained",
"linear in the START'S log-value") that hold in the reading the statement's
own qualifiers give them and fail only in a per-window or bounded-orbit
reading in which the quantity they describe (a depth-growth rate) is not the
object of the clause; the displays they follow are unconditional and exact.
This is the same class the prior cycle's grade treated as an integrator
wording item (its finding 7), and I treat it the same way: a precision
defect to disclose and repair, not a counterexample to the frozen
statement. Findings 6 and 7 are wording; 8 is a weaker-than-proved
hypothesis; 9 and 10 are disclosed evidence-coverage notes. The verdict
refutation-failed is warranted.

**Verifier quotations.** The card's current Standing characterizes the prior
cycle's record (`refutation_review_4b32b39b7`: verdict refuted-as-stated on
[d1] alone, grade PASS, no tier asserted); I read that record's `grade.md`
and the characterization is accurate. The new Standing text must quote this
grade with the same fidelity.

## 4. Dependencies

L521 consumes exactly two ledger rows, L29(i) and L63(ii), cited in the
statement and the proof and declared in `depends_on`; the proof cites no
other claim (the string L3 is the constant log2 3). Standing: at the frozen
revision `715492558`, both rows read `proved`, tier 1, no stale mark. At the
live main checkout HEAD `0a8196263` (one commit past the frozen revision,
of which `715492558` is an ancestor), both rows read the same, and neither
premise's card changed. The dependency requirement of part (e) is met in the
live ledger as of grading; the integrator re-checks at filing (condition 2).

## 5. Conditions and notes for the integrator

1. **File the record durably.** Place under
   `collatz/theory/g1_tower/L521_lock_pinch_package/evidence/verify/` (the
   corpus's `refutation_review_<revision>` pattern suggests
   `refutation_review_715492558/`): the reviewer's `report.md`, this
   `grade.md`, the reviewer's `attacks.py` and `swap_search.py`, the ten
   `planted_*.py` controls, the grader's `grader_check.py`, and the captured
   outputs of each run. Scratch-only code does not satisfy the contract's
   recomputation requirement; the acceptance is not relied on until the code
   and report are in the tree. Remove no verdict-bearing content; the
   records may drop nothing but names of seats, sessions and harnesses (none
   are present).
2. **Live-ledger check at filing.** L29 and L63 must still read `proved`,
   tier at least 1, no `standing: stale` mark in `collatz/standing.md` at
   the filing commit. If either has changed, hold the promotion and return
   to a grader.
3. **Card standing.** The card records tier 1 citing this grade, names the
   reviewer and grader by role and model only ("fresh-context session,
   Claude Fable 5.1"; "separately spawned fresh-context grader, Claude Fable
   5.1"), asserts no tier of its own, and discloses the ten findings with
   their severities. The acceptance covers the statement bytes at
   `715492558`. Repairs the findings invite are edits to reviewed bytes to
   be disclosed when made: the LP0 label (`main.py` lines 12-14 and
   190-196: the certificate 372^24 < 2^39 123^24 certifies delta*_41 > 8/13)
   and the LP5 failing-input sentence (lines 56-57: only the right-hand-side
   swap, or dropping the funding filter, fails LP5) are evidence-only and do
   not touch the statement; naming the o(1) hypothesis in (e) and the proof,
   the [d2] gloss, and Route 2's anchor value are statement or proof wording
   and are governed by the frozen-statement rule as the corpus applies it,
   so make them with disclosure and without re-asserting the tier for text
   this record did not review.
4. **Consumers.** L308, L309 and L305 read (a), (b), (c), [d2], (e) and (d)'s
   floor, all of which survived; no consumer reassessment follows from this
   grade.
5. **Grader's own footprint.** I edited nothing under the worktree or the
   repository and staged or committed nothing; my writes are this file and
   `grader_work/` beside it in the reviewer's scratch folder.
