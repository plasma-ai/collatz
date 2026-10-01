---
name: theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/grade
title: Grade of the L20 refutation-charge review
desc: |
  Grade of the L20 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence
  checks, hand re-derivations of the threshold form, the per-class collapse
  and the tail residuals, the nine minimal counts recomputed by an own
  machine with a pairwise distinguishability certificate, reruns of the
  author evidence, the reviewer's legs and the retained harness; grade PASS,
  tier 1 for L20 at 01e88d5a0, no premise condition, no tier 2.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# Grade of the L20 refutation-charge review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.

- Report graded: `report.md` in this folder
  (`collatz/theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/report.md`;
  reviewer: fresh-context session, Claude Fable 5.1; verdict
  **refutation-failed**).
- Subject: L20 (D_k exactly regular) frozen at revision `01e88d5a0`
  (`01e88d5a0095d98557da460abc3b43cf79eda510`), read in a read-only
  worktree of that revision, whose HEAD is that commit with a clean tree.
  Repository-relative paths of the subject:
  `collatz/theory/models_computation/L20_dk_exactly_regular/_index.md`
  (statement field, Conventions and Scope paragraphs),
  `.../L20_dk_exactly_regular/_proof.md`, `.../evidence/_index.md` (less the
  `verify/` paragraph), `.../evidence/main.py`, `.../evidence/util/dk_dfa.py`,
  and `tools/` at the same commit as required input.
- Review kind: refutation-charge whole-claim review seeking tier 1 (no Lean
  declaration exists for L20; this is not a fidelity audit).

## Grade: PASS

**Tier asserted: 1.** Under `wiki/verification.md` (Independence and the
assignment; Grading and claim standing) a PASS grade on a refutation-charge
whole-claim review whose verdict is refutation-failed is the tier-1
acceptance. The card records tier 1 citing this grade and asserts none of
its own. No tier 2 is asserted or available: there is no Lean declaration
for L20 in the tree.

## (1) Contract check — every required part present

Checked against "Report contract — void if any part is missing":

- Subject block: reviewer role and model, charge, frozen commit (short and
  full object), extraction folder and the repository-relative paths it was
  taken from, exact scope and convention, read set, code location and
  rerun instructions for both the author evidence and the reviewer legs.
  Present.
- Independence section: separation from authorship, allowed material and
  what was actually read, frozen-subject-unchanged check (`git show` byte
  comparison), no messages, no delegation, exposure statement. Present.
- (a) Restatement in the reviewer's own words, preserving the map, the
  undefined sigma(1), the LSB-first canonical encoding, the "EXACTLY"
  equality-of-sets clause, the per-class collapse with N_c and M_c, the
  even-k census, the nine counts with the dead state counted, and the Scope
  exclusions. Present and faithful to the frozen statement field (I
  re-mapped each clause against the card's `statement:` text).
- (b) Checklist verdicts: all seven canonical failure modes, all twelve
  named patterns, and the Collatz-specific 2-adic conjugacy item each carry
  an explicit verdict or an explicit "inapplicable"; the verifier-quotation
  item is correctly deferred to the grader, as the checklist itself
  provides. Present and complete.
- (c) Weakest steps: three, re-derived (Terras bijection, per-class
  collapse, machine-language-versus-count gap). Present.
- (d) Strongest attack: the exact minimal counts by structurally different
  routes and the c = 0, c = 1 boundary attack on "EXACTLY". Present.
- (e) Dependencies: `depends_on` empty; L22, L129, L21, L69 classified
  individually as non-premise mentions; dependency reading recorded from
  `standing_rows.md` at `01e88d5a0`. Present.
- Attacks (ten, numbered), numbered findings (F1–F8), verdict spelled in
  full, limitations, independence facts. Present.

No part is missing. The report is not void.

## (2) Independence check

- Read set. The report discloses the extraction folder, `tools/`
  (`__init__.py`, `core/maps.py`, `core/orbits.py`, `core/words.py`,
  `core/harness.py`, import lines of `cli/*.py`), `wiki/verification.md`
  and `wiki/anatomy.md` "Tiers". All are allowed: the extraction is the
  frozen subject, `tools/` is a required input the evidence imports, and the
  two law pages are the contract. I confirmed that no file under `tools/`
  mentions L20 or its cluster, so the `tools/` reading exposed no claim
  narrative.
- Extraction fidelity (my own check). `git show 01e88d5a0:<path> | cmp`
  finds `_proof.md`, `evidence/main.py` and `evidence/util/dk_dfa.py`
  byte-identical to the extraction; `diff` on `evidence/_index.md` shows
  exactly one removed paragraph, the `verify/` link paragraph the law
  excludes; the `statement:` field, the Conventions paragraph and the Scope
  paragraph in `statement.md` are verbatim the card's text at the commit.
  The preparer's note describes only the extraction's construction and
  carries no mathematical content.
- Delegation and messages: the report states none were used or received,
  and nothing in its content suggests otherwise.
- Content test. Nothing in the report could only have come from excluded
  material. The card's Standing paragraph, the `verify/` leg's "third
  comparator semantics", the Shallit–Wilson anchor, the research doors and
  the earlier round's narrative are absent from the report. The odd-k
  sizes the reviewer records as an aside were computed by its own
  `extras.py` (retained with the report) and are mathematical facts, not
  narrative. The reviewer's tail construction (value-tracking with
  saturation) differs from both the author's relation comparator and the
  retained leg's boolean flag, so no attack direction followed excluded
  text.
- Exposure: none disclosed, none found. No materiality ruling is needed.
- The frozen commit resolves; `tools/` is unchanged between `01e88d5a0` and
  the worktree HEAD (which is that commit).

Independence is established.

## (3) Mathematical core — my own checks

I did not take the verdict on trust. Grader work files: `grader_check.py` and
`grader_check.log`, filed in this folder; the author-evidence and `verify/`
copies extracted with `git archive 01e88d5a0` and the reviewer-legs rerun
were scratch at grading time and are not filed.

**Load-bearing step 1 — exact threshold form and per-class collapse
(_proof.md Steps 1 and 3), re-derived by hand.** With prefix p of length
j, a_p ones, rho_p from rho' = 3^v rho + v 2^i, the affine identity gives
T^j(n) = (3^{a} n + rho)/2^j on the class of p. Multiplying T^j(n) < n by
2^j > 0: n(2^j - 3^a) > rho. Here d = 2^j - 3^a is never 0 (unique
factorization) and rho >= 0 because every recursion step adds a
nonnegative term, which is exactly where b = +1 enters. If d < 0 the left
side is <= 0 while the right side is >= 0, so the strict inequality fails
for every n >= 1; if d > 0 it holds iff n >= floor(rho/d) + 1. Grouping by c mod 2^k, every prefix of length
j <= k of a class member is a prefix of c's word, so n in D_k iff some dip
level j has n >= N_{p_j}, iff n >= min_j N_{p_j} = N_c; with
n = c + m 2^k, m >= 0, that is m >= ceil((N_c - c)/2^k), clamped at 0.
This is an equality of sets at every step, so "EXACTLY" is warranted, and
each class contributes a ray, so the union over finitely many classes is
regular. My own code (`grader_check.py`, sections 1–2) confirms the
threshold form on n <= 2^12, j <= 12, and at every even k <= 18 confirms
for every class that my own recursion's M_c equals the least member found
by direct orbit scan, that members at m >= M_c are in D_k and members at
m < M_c are not (m <= 5), that dead classes have no member m <= 5, and that
the census of M_c over dip classes is exactly {0, 1}, with the M_c = 1
classes being exactly c = 0 (N_0 = 1) and c = 1 (N_1 = 2) at every even k
— the reviewer's F6 data reproduce.

**Load-bearing step 2 — the exact minimal counts.** By hand: for a word w
of length >= k in a dip class with M_c <= 1, its residual is A =
{empty} u B when the last letter is 1 and the high part read so far is
>= M_c, and otherwise B = {nonempty words ending in 1} (when M_c = 1 and no
high 1 has been read, the last letter is 0 — for c in {0, 1} the top bit
of c is 0 at k >= 2 — and any continuation ending in 1 supplies the missing
1, so the residual is again B); dead classes give the empty residual. So
the tail contributes exactly the three residuals A, B, empty, and the
Nerode count is the number of distinct trie residuals plus these three
minus overlaps, which is the shape the reviewer's census reports (trie N +
3 - 3 for k >= 4, trie 3 + 3 - 1 at k = 2). At k = 2 I re-derived
D_2 = evens u {n = 1 mod 4, n >= 5} (T^2(n) = (3n+1)/4 < n iff n > 1 on
the 1 mod 4 class; the 3 mod 4 class rises) and the five residuals L_2, B,
0B, A, empty, matching the reviewer's attack 2. By machine: my own DFA
(trie plus a boolean geq/last tail, valid because M_c <= 1 is established
above), my own partition refinement, and a backward-BFS pairwise
distinguishability certificate give 5, 7, 10, 25, 38, 75, 118, 352, 645 at
even k = 2..18, with every pair of minimized states distinguished (longest
witness 6 at k = 18), exactly one dead state, agreement with the orbit
oracle on n <= 2^16 and 3000 seeded random n < 2^64 per k, and rejection
of the empty word and of non-canonical words. The certificate proves no
smaller complete DFA recognizes the minimized machine's language; that the
language is L_k rests on the collapse above, the finite agreement, and the
reviewer's product walk (leg E), which proves the author's machine and the
reviewer's recognize the same language for all words.

**Reviewer code read.** I read the reviewer's `build_my_dfa`,
`canonical_residual`, `residual_census` and `equivalent`. The census maps
each residual to a subset of Z_{>=0} under val; this is faithful because
every nonempty word in a residual of L_k must end in 1 and canonical
words are in bijection with positive integers, with the empty word carried
as the accept0 flag. The ray thresholds (c' + P max(M_c, [c' = 0])) and
the period-halving canonicalization are correct: greedy halving reaches
the minimal power-of-two period because the set of valid power-of-two
periods is downward closed, and the least-element vector at that period
is a function of the set alone. The tail enumeration to i' <= 2 covers all
tail residuals for M_c <= 1. The product walk over reachable pairs is the
standard exact equivalence test.

**Reruns (all from frozen bytes or the reviewer's retained scratch).**

- Author evidence, extracted with `git archive 01e88d5a0`, run with
  `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<worktree> python3 main.py
  [--quick]` on system Python 3.13.12 with `typer`: quick 22/22 checks,
  exit 0, 0.19 s; full 44/44 checks, exit 0, 8.1 s (docstring "~13 s" is
  machine-dependent; the check counts match the transcript).
- Reviewer legs A–E (`l20_independent.py`, copied and rerun against the
  extraction and the worktree `tools/`): 161 `[ok]` lines, `ALL REVIEWER
  CHECKS PASS`, exit 0, 30 s. The planted-control logs show each of the
  seven mutations failing the author harness as the report states.
- Retained `evidence/verify/run.py` (grader-side, outside the reviewer's
  subject): six legs E/O/X/S/M/H all PASS, exit 0, 5.5 s.

**Findings assessed.** F1 (Step 0 wording: v_0 for v_j; "odd number
3^a 2^j" for the odd quotient step 3^a) is real and not load-bearing — the
bijection argument is correct as re-derived. F2 (Scope paragraph says
"step 2" for the threshold trichotomy, which is Step 1 of `_proof.md`) is
real and cosmetic. F3 (statement says "every class c" where M_c is only
defined for classes with a dip level) is a genuine imprecision of the
statement surface; the only meaningful reading is "every class with a dip
level", which holds. F4 (class description admits n = 0 for c = 0) is
handled by M_0 = 1. F5–F8 are informational and accurate. None is a
counterexample, an unproved load-bearing step, or a checklist failure. I
found no further defect.

**Dependencies (e).** From the frozen proof and statement, no claim is
consumed as a premise. L22 appears once in the proof's closing "data, not
claims" paragraph and in the Conventions cross-reference; L129 is a
scoping pointer; L21 and L69 are convention cross-references. At
`01e88d5a0` the live ledger row is
`| L20 | ... | models_computation | proved | 0 | |` with no stale mark.
With `depends_on: []` the (e) reading is vacuous under the frozen and the
live ledger alike.

**Verifier quotations (grader's non-blind check).** The card's Standing
paragraph characterizes the earlier round's retained harness accurately
(the six legs run green, "Exit 0 = all six legs green" holds) and states
plainly that no report or grade of that round is retained and that it
warrants no tier. The front-matter tier is 0, matching the ledger. No
absent or reversed ruling is quoted.

## (4) Verdict on the grade

The report meets the full contract, the reviewer's independence is
established, the verdict refutation-failed is warranted by what I checked
(the exact collapse and the nine counts re-derived and recomputed by my
own routes, the author evidence and both independent harnesses rerun
green), and no finding is load-bearing. **PASS.**

## (5) Tier assertion and conditions

Tier 1 is asserted for L20 at revision `01e88d5a0`, by this grade, under
`wiki/anatomy.md` "Tiers" and `wiki/verification.md`. Conditions on the
filed record:

1. Retain the reviewer's independent legs (`l20_independent.py`,
   `extras.py`, and the planted-control description) under
   `collatz/theory/models_computation/L20_dk_exactly_regular/evidence/verify/`
   with repository-relative rerun instructions; the scratch paths in the
   report are replaced by repository-relative paths at filing (mechanical
   path maintenance, subject unchanged). A scratch-only implementation
   does not satisfy the recomputation requirement.
2. The card records tier 1 citing this grade and the report, names the
   reviewer and the grader by role and model only (fresh-context session,
   Claude Fable 5.1, each), asserts no tier of its own, and reconciles its
   Standing prose and the Roadmap "Tier 1" item in the same change; the
   ledger is regenerated. Any card sentence characterizing this review is
   checked against the report by the integrator.
3. The acceptance covers the frozen bytes at `01e88d5a0`. If the author
   repairs the wording slips F1–F3 (F3 touches the `statement:` field), the
   card's standing line must say that the current text is not the reviewed
   text; the repairs are recommended but are not conditions of this PASS.
4. Dependency standing at filing: `depends_on` is empty; no premise row
   needs re-reading.
5. No tier-2 assertion: no Lean declaration exists for L20, so the
   clean-checkout Lean gate condition does not arise.

Verdict words in full: the reviewer's verdict is refutation-failed; the
claim is not refuted-as-stated.
