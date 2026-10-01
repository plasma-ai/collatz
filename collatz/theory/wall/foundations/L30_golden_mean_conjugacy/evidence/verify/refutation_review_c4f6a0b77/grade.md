---
name: theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/grade
title: Grade of the L30 refutation-charge review
desc: |
  Grade of the L30 refutation-charge whole-claim review at subject revision
  c4f6a0b77 by a separately spawned fresh-context session (Claude Fable 5.1):
  contract and independence checks, an immaterial ruling on the reviewer's
  two extra law sections, hand re-derivations of the C-time gluing and of
  clause (v) checked on rational 2-adic points, reruns of the author
  evidence, the reviewer's leg and two planted controls; grade PASS, verdict
  refutation-failed confirmed, tier 1 asserted.
tags: []
sources: []
created: 2026-09-18T13:39:38Z
updated: 2026-09-18T13:39:38Z
---

# Grade of the L30 refutation-charge review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Distinct from the author of L30 and from the reviewer; given only this
grading assignment.

- **Report graded:** `report.md`, filed beside this grade in
  `collatz/theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/`,
  with its independent leg `independent_leg.py` and planted controls
  `planted/p1_*.py … p7_*.py` in the same folder.
- **Subject:** L30 (golden-mean conjugacy) frozen at revision c4f6a0b77
  (`c4f6a0b771395d71e2b878808c0170387a44842f`), paths
  `collatz/theory/wall/foundations/L30_golden_mean_conjugacy/_index.md`
  (statement field, Conventions paragraph, Scope paragraph), `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`, and the L30 row of
  `collatz/standing.md`; shared code `tools/` at the same revision.
- **Review kind:** refutation-charge whole-claim review; reviewer's verdict
  **refutation-failed**.

## Grade: PASS

## Tier asserted: 1

Under the tier law (`wiki/anatomy.md` Tiers; `wiki/verification.md`
Independence and the assignment), a PASS grade on a refutation-charge
whole-claim review whose verdict is refutation-failed is the tier-1
acceptance. This grade is that acceptance for L30 at c4f6a0b77. The card
records tier 1 citing this grade and asserts none of its own.

## 1. Contract check — every required part present

Checked against `wiki/verification.md` "Report contract":

- Subject block: reviewer role and model, independence facts, frozen
  revision (short and full hash, confirmed as worktree HEAD), the
  repository-relative paths read and the exact cut of the card
  (statement field, Conventions, Scope), the exact claim scope and
  convention `[map: C on Z_2; shortcut T named in the conjugacy
  factorization]`, and the independent reasoning and code location with
  rerun instructions. Present.
- Author evidence rerun: verbatim line, both modes, exit codes and
  timings. Present.
- Attacks: ten numbered attacks with outcomes. Present.
- (a) Restatement preserving quantifiers, scope and convention. Present
  and faithful (checked clause by clause against the statement field).
- (b) Checklist verdicts: all seven canonical failure modes, all twelve
  named patterns, the Collatz-specific 2-adic conjugacy item, and the
  two neighbouring disciplines each carry an explicit verdict. Present;
  no silence.
- (c) Weakest steps: three re-derived (level-k bijection to
  homeomorphism; C-time gluing; nonatomicity and Markov arithmetic).
  Present.
- (d) Strongest attack: closed-form density of nu on residue classes
  against the Markov ledger, plus the periodic-point census. Present.
- (e) Dependencies: `depends_on: []`; no claim id in proof or evidence;
  confirmed by my own reading of the frozen proof. Present.
- Numbered findings (four, each with severity). Present.
- Dependency standing read at filing (L30's own row only; nothing
  pending). Present.
- Verdict written in full: refutation-failed. Present.
- Limitations. Present.
- Independence section with allowed set, actually-read set, unchanged
  subject, exposure and no-delegation facts. Present.

No part is missing; the report is not void.

## 2. Independence check

- The reviewer read the five extraction files, six `tools/` files,
  `wiki/verification.md`, and `wiki/anatomy.md` "Tiers" plus, beyond the
  assignment's named section, its "Collatz-specific" section and heading
  list. The two extra sections are law pages, not claim content.
  **Materiality ruling: immaterial** — by the content test nothing in
  the report could only have come from them, and neither the direction
  of any attack nor the strength of the refutation charge followed them.
- I reproduced the reviewer's disclosed git commands. `git diff --stat
  c4f6a0b77 HEAD -- <L30 paths> tools/` prints nothing (worktree is at
  the frozen commit), and `git show c4f6a0b77:<path> | diff -q -
  <extraction>` reports the proof, `evidence/main.py` and
  `evidence/_index.md` byte-identical. No card body bytes reached the
  reviewer through those commands.
- Content test against the excluded card body (which I, not blind, read
  in full): the card's Standing paragraph describes an earlier unrecorded
  review (Terras to depth 20, preimages mod 2^17, admissible words of
  length <= 18). The report's depths (k <= 16, k <= 14, k <= 12, j <= 10,
  m <= 24, n <= 12) and its distinct attacks (backward inverse Terras,
  transfer-matrix counts, closed-form Haar density of nu, Perron–Frobenius
  equation, Lucas-number periodic census) do not appear on the card. The
  sharp maximum (2/3)(1/2)^floor(m/2) and the C-time count
  c(i) = i + #odd are on the frozen proof page, which was in the read
  set. Nothing in the report could only have come from excluded
  material.
- No messages, no delegation, no tree search; the only grep was over
  `tools/`. The independent leg imports only `sys`, `fractions`,
  `itertools`, `math` (verified).
- The reviewer identifies itself by role and model only. The report
  contains no person, seat, session or harness names.

Independence is met.

## 3. Mathematical core — grader's own checks

I did not take the verdict on trust. Beyond rerunning both programs I
re-derived the two most load-bearing steps and ran my own checks by a
route structurally different from both author (positive integers via
`tools`) and reviewer (residue classes with precision tracking): exact
rational 2-adic points p/q with q odd, parity read from the numerator.

1. **C-time gluing pi = psi o Q ((iii)).** Re-derived: with t = Q(x) and
   c(i) = i + #{j < i : t_j = 1}, an even T-step is one C-step appending
   0; an odd T-step is C(y) = 3y + 1 (even) then halving, appending
   (1, 0) and landing on T(y). Induction on i gives C^{c(i)}(x) = T^i(x)
   and the prefix identity; c(i) >= i closes it. Checked on 411 rational
   2-adic points (including 0, -1, -1/3, 1/3, 4/5, 2/5, 1/5, 8/5, and
   400 random p/q with odd q) for 60 T-steps: 0 failures, no factor 11.
2. **(v): C-invariance and nu(odds) = 1/3.** Re-derived the reviewer's
   closed form independently: x in r + 2^k Z_2 iff Q(x)|_k = w, and by
   unique parsing pi(x) starts with psi(w) iff Q(x)|_k = w, so
   pi(r + 2^k Z_2) = [psi(w)]; psi(w) has k + |w|_1 symbols, |w|_1
   transitions from 1 (weight 1) and k - 1 from 0 (weight 1/2), so
   nu(r + 2^k Z_2) = pi_0(r mod 2)(1/2)^(k-1) = (4/3)2^-k (r even),
   (2/3)2^-k (r odd). C-invariance on a class B: for even r,
   C^-1 B = 2B (even class mod 2^(k+1), mass (2/3)2^-k) union (B-1)/3
   (odd class mod 2^k, mass (2/3)2^-k), sum (4/3)2^-k = nu(B); for odd r,
   C^-1 B = 2B of mass (2/3)2^-k = nu(B). My code confirms the closed
   form, total mass 1, nu(odds) = 1/3 and C-invariance on every class
   for k <= 10, with my own cylinder-mass function: 0 failures.
3. Also checked: preimage structure at rational points (C(-1/3) = 0,
   C(1/3) = 2, (y-1)/3 odd for even y); sharp maximum cylinder mass
   (2/3)(1/2)^floor(m/2) and the pairing bound for m <= 18; Haar defect
   3/2 / 1/2 and T-invariance of Haar on balls j <= 8; level-k Terras
   bijection k <= 14 with residue 0 included. All 0 failures.
4. Author evidence rerun from the frozen worktree: `--quick` exit 0,
   `ALL CHECKS PASS (7 checks)`, 0.148 s; full exit 0, 0.614 s. Matches
   the report and the evidence index.
5. Reviewer's `independent_leg.py`: exit 0, all 18 checks pass, 3.98 s.
6. Planted controls: all seven mutant diffs inspected; each is a genuine
   single-point mutation of the author harness (stationary vector,
   substitution block order, defect expectation, parity predicate, C
   replaced by T in the itinerary, bound exponent, C-words for T-words);
   `.out` files show the expected failing leg, and I reran p1 and p5
   (exit 1 both). Every author leg has a failing input.

The reviewer's classification of its findings is sound. Finding 2
(T-invariance of Haar asserted in (v) but not written out on the proof
page) is a missing one-line deduction whose ingredients (Q_* Haar =
Bernoulli(1/2, 1/2), Q o T = sigma o Q, sigma-invariance of Bernoulli)
are all proved on the page; I concur it is not an unproved load-bearing
step. Finding 1 ("natural" reference measure) is interpretive wording
fenced by the quarantine sentence and the Scope paragraph; not a leak
under the 2-adic conjugacy item.

**One correction to the report, not affecting the verdict.** Finding 3
says the evidence bound mu[w] <= (1/2)^floor(m/2) "is implied by the
proof's pairing bound (2/3)(1/2)^floor((m-1)/2) only for m >= 2". That
range is wrong: for even m the pairing bound (4/3)(1/2)^(m/2) is weaker
than the evidence bound, so the implication holds exactly for odd m (and
from the sharp maximum for all m). The substantive point of the finding
— that the author's evidence exercises neither bound stated on the proof
page and that both hold — is correct, and the finding is a note.

The verdict refutation-failed is warranted by what I checked.

## 4. Conditions of this acceptance

1. **Durable record.** File `report.md` and `independent_leg.py` under
   `collatz/theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/`
   together with this grade, identified by revision c4f6a0b77 and the
   repository-relative paths above. Replace the report's scratch-folder
   citations (the scratch-folder paths, the `PYTHONPATH=` launch
   line) with the filed repository-relative paths and a rerun line that
   works from a clone; this is mechanical path maintenance and must
   leave revision, scope, findings and verdict unchanged. File the seven
   planted mutants or record their one-line diffs so the decoration
   check is reproducible.
2. **Card reconciliation in the same change.** Set the front-matter tier
   to 1 citing this grade; record reviewer and grader by role and model
   (reviewer: fresh-context session, Claude Fable 5.1; grader: separately
   spawned fresh-context session, Claude Fable 5.1); replace the Standing
   sentences about the earlier unrecorded review that "confers no tier";
   state the reviewer's read-set exposure (the two additional law
   sections of `wiki/anatomy.md`) and this immaterial ruling in the
   record's index page and the card's Standing paragraph; check the
   Roadmap item for the retained record. Regenerate `collatz/lemmas.md`
   and `collatz/standing.md` and run the gate.
3. **Reviewed text is the current text.** The statement field, proof and
   evidence at filing must equal the c4f6a0b77 bytes, or the standing
   line must say otherwise. Adding the one-line T-invariance deduction
   (Finding 2) or tightening the "natural" wording (Finding 1) would
   change reviewed bytes; if either edit is made, disclose it on the
   standing line rather than presenting this review as having assessed
   it. Neither edit is required for this acceptance.
4. **No pending dependencies.** L30 consumes no claim; this acceptance
   is unconditional on any other claim's standing.
