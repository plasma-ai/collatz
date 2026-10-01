---
name: theory/g2_divergence/b1/L10_parity_words_above_floor/evidence/verify/refutation_review_a9fa24a6a/grade
title: 'Grade: L10 (parity words above the floor) refutation-charge review'
desc: |
  Grade of the L10 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence
  checks with the reviewer's disclosed exposure resolved, the grader's
  re-derivation of the (a') one-class law by a third route, of Cap 2's
  integer pin and of the window algebra, and reruns of the author
  evidence, the reviewer's leg and four mutants; grade PASS, tier 1
  asserted conditional on L9 standing at tier at least 1 without a stale
  mark at integration.
tags: []
sources: []
created: 2026-09-18T04:13:00Z
updated: 2026-09-18T04:13:00Z
---

# Grade: L10 (parity words above the floor) refutation-charge review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.

**Grade: PASS.** Tier asserted: **1, conditional on dependency standing at
integration** (see Tier assertion). The report meets the whole contract, its
independence record is complete and its one disclosed exposure is resolved
below, and its verdict **refutation-failed** is warranted by my own checks.

## What was graded

- Report:
  `collatz/theory/g2_divergence/b1/L10_parity_words_above_floor/evidence/verify/refutation_review_a9fa24a6a/report.md`
  (reviewer: fresh-context session, Claude Fable 5.1; verdict
  refutation-failed).
- Subject: revision `a9fa24a6a` (`a9fa24a6a4db77c155acdac8bdca4b0df2d4e4dc`),
  read from a read-only worktree of that revision (`git rev-parse HEAD`
  matched; `git status --short` clean before and after grading). Paths read
  by the grader:
  `collatz/theory/g2_divergence/b1/L10_parity_words_above_floor/_index.md`
  (whole file), `.../_proof.md` (whole file), `.../evidence/_index.md` and
  `.../evidence/main.py` (whole files; `main.py` executed from a scratch copy
  with bytecode writing disabled so nothing was written under the worktree),
  `collatz/theory/g2_divergence/b1/L9_bad_set_structure/_index.md` (frontmatter
  only), `collatz/standing.md` (header, rows L9 and L10, lines 25-26),
  `collatz/lemmas.md` (header, rows L9 and L10), `wiki/verification.md` (whole
  page), `wiki/anatomy.md` (headings and `## Tiers`). No research page, roadmap
  other than the L10 card's own, other review, other grade, or
  `evidence/verify/` folder was read.
- Grader's own checks: rerun of the frozen evidence program, rerun of the
  reviewer's `work/attacks.py` and four of its mutants, and an independent
  stdlib script (`grader_check.py`, in the grader's scratch; exact
  integer/Fraction arithmetic, one 50-digit Decimal margin) taking a
  different route from both author and reviewer for (a').

## (1) Contract check — every required part present

| Part | Present | Where |
| --- | --- | --- |
| Subject block: role, independence facts, frozen commit, paths, exact scope and convention, independent reasoning and code location with rerun instructions | yes | `## Subject` |
| Independence section: separation from authorship, allowed vs. read material, subject unchanged, exposure disclosure | yes | `## Independence` |
| (a) Restatement preserving quantifiers, scope conditions, convention | yes | `## (a) Restatement` |
| (b) Item-by-item checklist verdicts: 7 canonical modes, 11 named patterns, Collatz 2-adic item, two neighbouring disciplines | yes, each marked (pass, no instance, or inapplicable) | `## (b) Checklist verdicts` |
| (c) Weakest steps re-derived (up to three) | yes, three | `## (c) Weakest steps, re-derived` |
| (d) Strongest attack and why it failed | yes | `## (d) Strongest attack` |
| (e) Dependencies with the standing reading used | yes; L9 tier 0 at `a9fa24a6a`, clause-by-clause reach | `## (e) Dependencies` |
| Attacks exhibited | yes, 17 independent attacks plus evidence rerun and 9 mutants | `## Attacks run` |
| Numbered findings | yes, 5 | `## Findings` |
| Verdict spelled in full | yes, refutation-failed | `## Verdict` |
| Limitations | yes | `## Limitations` |
| Independence facts | yes | `## Independence facts` |

Nothing is missing, so the report is not void.

## (2) Independence check

- Disclosures: fresh context; only the assignment received; no messages sent
  or received; nothing delegated; nothing created, edited or deleted under
  the worktree or the main checkout; no broad search (`grep` confined to the
  ledger rows and locating the seven imported tool definitions). I confirmed
  the worktree is clean at `a9fa24a6a`.
- Read set: the report lists exactly the allowed material and states what was
  not read. Its content is derivable from the statement, proof and evidence:
  every attack targets a clause or a proof step of the frozen bytes; the two
  hardened clauses ((a') and Cap 2's integer pin) are flagged as load-bearing
  in the statement itself, so attacking them needs no outside prompt.
- One exposure, disclosed by the reviewer: printing the card `_index.md`
  whole put its Standing and Roadmap sections in view, which the assignment
  excluded. Resolution: the exposed text is committed content of the frozen
  claim card, not private advocacy; it carries no mathematical content beyond
  the statement and proof, no retained verdict and no grade (it says so
  itself); the attack areas it names in one sentence are the obvious ones from
  the statement; and the report's attacks (sharpness of t, exact packing
  ratios, cyclic-versus-linear enumeration, nine mutants, a 400017-pair window
  sweep) go far beyond that sentence. No part of the report could only have
  come from excluded material. I accept the disclosure; the review qualifies
  as independent. For future assignments on this corpus: have the reviewer
  extract the card's frontmatter, or state that the whole card file is in the
  read set, since the statement and the Standing prose share one file.

## (3) Mathematical core — spot-checked, not taken on trust

Re-mapping of the restatement against the card's `statement:` field: the
hypotheses and conclusions of (a), (a'), (b) (identity, Cap 1 with real
W > 0, Cap 2 with integer W and pairwise distinct values, the real-W
falsity sentence), (c) (hypothesis n_j > V for all j <= k with k >= 1, the
display, the B-orbit liminf, the three B_div sentences) and (d) (a >= 1,
e >= 1, the periodic identity, a/p < log2/log6, the pinning chain under
"every cycle value exceeds an integer W >= 1", the 2^{-70} bound at W = 2^68,
the pinned interval) all match, quantifier for quantifier.

Steps I re-derived myself (the two most load-bearing plus the (c) algebra):

1. **(a') t formula and one-class law.** {10, 0} is a prefix code, so a
   length-l C-prefix w determines and is determined by the first t T-parities
   with t = l - a (w ends in 0) or l - a + 1 (w ends in 1); the trailing 1
   loses nothing because the next C-letter after an odd value is forced 0.
   Terras: n mod 2^t -> first t T-parities is a bijection (induction on t;
   both branches are bijections mod 2^{t-1} because 3 is invertible). Hence
   exactly one class mod 2^t. Grader computation by a third route (iterate
   every n <= 8 * 2^l, group by prefix, compare each group with a full
   residue class): for all l <= 12, every realized prefix is 11-free, every
   11-free word appears (Fibonacci count matches), each group is exactly the
   class mod 2^t(w), and shifting a realizer by 2^{t-1} leaves the class
   (t is sharp). All pass.
2. **Cap 2 packing and the integer pin.** Distinct integers > integer W
   sorted give m_i >= W + i; termwise monotonicity gives the display;
   log(1 + y) <= y and 1/(W + i) <= integral of dx/x over [W + i - 1, W + i]
   give the outer bound. For real W = 33/2 the single value 17 satisfies
   17 < W + 1, and 1/51 > 2/105 (105 > 102) falsifies the display. Grader
   computation: display and outer bound hold for every packing of a distinct
   integers in (W, W + a + 6], W <= 30, a <= 6, with max true/display ratio
   exactly 1; the falsifier arithmetic is exact. All pass.
3. **(c) display and unbounded drift.** log n_k = log n_0 + D(k) + E(k),
   n_k > V, Cap 1 at W = V, D(k) = a log 6 - k log 2 give
   a(log 6 + 1/(3V)) > k log 2 + log(V/n_0); dividing by k >= 1 is the
   display. Unbounded drift: bounded D forces n_0..n_k <= G(k) with
   G(k)^3 linear in k while k + 1 distinct positive integers need
   k + 1 <= G(k), a cubic under a linear function — impossible. Grader
   computation: the display holds on all 58543 (segment, tight floor) pairs
   for n_0 <= 1000 with the exact sufficient check
   6^a (3V' + a) n_0 > 2^k * 3V'^2 never missing; min per-k margin 1.0e-4 > 0
   (the reviewer's 7.2e-4 is the absolute margin on n_0 <= 2000; consistent).
4. **(d) cyclic bound and constant.** Cyclic 11-free words have at most
   floor(p/2) ones (p <= 16 enumerated; the linear bound ceil(p/2) would not
   suffice), and e < 3 gives log 6 > 1, so 6 W log 6 > 4W = 2^70 at W = 2^68.
   Trivial-cycle identity and the 3n-1 reversal on the cycles through 1, 5,
   17 are exact.

Reruns:

- Frozen `evidence/main.py`: `--quick` 11 checks, exit 0, 0.19 s; full 11
  checks, exit 0, 0.96 s; `--help` exit 0. Matches `evidence/_index.md`.
- Reviewer's `work/attacks.py` (stdlib only): 17 of 17 attacks produce no
  counterexample, 34 s.
- Mutants (each a one-line plant, confirmed by `diff` against a copy
  identical to the frozen `main.py`): M1 (t = l - a always) exit 1, legs 2b
  and 3 fail; M3 (falsifier display at W instead of W + 1) exit 1, leg 5b
  fails; M9 (odd branch 3n + 3) exit 1; M8 control (Cap 2 packed at
  W + i - 1) exit 0, as the report says.

Findings 2-5 of the report are accurate on inspection: (d) relies on the
page conventions for the domain Z_{>=1}; `main.py`'s docstring item 3 claims
"nothing else" for a leg that checks four members and one neighbour;
`_proof.md` cites "L9(0)(i)" while L9's clause (0) has no sub-item (i); leg 5
cannot see the W + i versus W + i - 1 distinction. None is a defect in the
statement or an unproved step in the proof. I found no additional defect.

## (4) Grade

**PASS.** The contract is met, independence holds, and the verdict
refutation-failed is warranted: the frozen statement and proof at
`a9fa24a6a` survived the reviewer's attacks and my spot-checks.

## (5) Dependency standing and tier assertion

Premise reading at `a9fa24a6a`: `collatz/standing.md` line 25 and the
matching `collatz/lemmas.md` row show **L9 proved, tier 0, no stale mark**;
L10 is proved, tier 0 (line 26). The report's clause-by-clause reach is
correct: (a), (a'), (b), the finite-k display of (c) and the conditional parts
of (d) consume no premise (the Terras bijection is a literature input the
reviewer re-proved; the L9(0) interleaving fact is elementary from the
definitions of C and T); the B-specific sentences of (c) and (d) consume
L9(b) and L9(c), which are author-recorded.

Under the report contract, a tier-0 load-bearing citation fails part (e). This
PASS is therefore the tier-1 acceptance under the following reading:

- **Tier asserted: 1**, taking effect at integration only if L9 stands at
  tier >= 1 with no `standing: stale` mark in the live ledger at that time.
- **Current reading (L9 tier 0 at `a9fa24a6a`): tier 1 is not in effect.**
  L10 keeps tier 0, records this PASS grade and the refutation-failed verdict,
  and its standing prose names L9's author-recorded standing as what the
  B-specific sentences inherit. The integrator applies the reading warranted
  at integration and supplies no tier assertion of their own.
- If L9 is accepted in the same integration, promote L9 first and L10 second
  and record that ordering on both cards. If L9 is promoted later, this
  acceptance takes effect then without a new review, provided the L10 subject
  is still the reviewed text at `a9fa24a6a` or differs only by edits the
  card's standing line describes as mechanical.

## Conditions

1. Dependency standing as stated above; no tier-1 mark on L10 while L9 is
   tier 0 or stale.
2. File the record under
   `collatz/theory/g2_divergence/b1/L10_parity_words_above_floor/evidence/verify/`:
   the report, this grade, and the reviewer's independent code `attacks.py`
   (stdlib only, exact arithmetic, `python3 attacks.py`, about 30 s) so the
   computational attacks are re-runnable from a clone. Replace the
   reviewer's scratch folder in the report's Subject block with the
   filed repository-relative path; the law requires removing names of seats,
   sessions and tool harnesses from filed records. The mutant files need not
   be filed; the report's attack table states each plant.
3. The card names the reviewer and the grader by role and model, cites this
   grade, and asserts no tier of its own; the Roadmap item "Tier 1 needs a
   retained record" is reconciled in the same change.
4. Non-blocking author repairs suggested by findings 2-4 (write "L9(0)" for
   "L9(0)(i)" in `_proof.md`; soften `main.py` docstring item 3 to what the
   leg computes; optionally restate "on Z_{>=1}" in (d)). Any such edit
   post-dates the reviewed revision; the standing line must say whether the
   current text is the reviewed text. None is needed for the tier.
5. Independence note for the integrator: the reviewer saw the card's Standing
   and Roadmap sections incidentally; this grade resolves that exposure as
   non-contaminating for the reasons in section (2).
