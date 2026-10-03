---
name: theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/grade
title: L496 grade
desc: |
  Grade of the L496 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence checks,
  reruns of the author evidence, the reviewer's legs and the M10b and M1
  controls, and the grader's own derivations and code (the threshold algebra,
  the C13 identity and N_m from L497's definition, Myhill-Nerode lower bounds
  for the size tables); grade PASS, tier 1 for L496 as of 2026-09-18 under
  five conditions, none on the statement's truth; no tier 2.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T21:05:00Z
---

# L496 grade

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Distinct
from the author and from the reviewer; received only this grading assignment.

- **Report graded:** `report.md` in this folder (refutation-charge
  whole-claim review, verdict **refutation-failed**).
- **Subject:** the paths named below as of 2026-09-18T14:25:53Z, read in a
  read-only worktree of the repository as it stood on that date, clean.
  Paths (under the `collatz/` wiki root):
  `theory/models_computation/L496_first_dip_automata/` `_index.md` (statement
  field, Conventions paragraph, scope sentences), `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`, `evidence/util/dfa.py`,
  `evidence/util/first_dip.py`; premise statement fields of L21, L497, L498;
  `collatz/standing.md` rows for L21, L497, L498. `evidence/verify/` and the
  card's Standing, Status, History and Roadmap text are outside the subject.
- **Law read:** `wiki/verification.md` (Independence and the assignment;
  Report contract; Grading and claim standing) and `wiki/anatomy.md`
  "Tiers", as of 2026-09-18T14:25:53Z.

## Grade: PASS

## Tier asserted: 1

Under the tier law and the verification contract, a PASS grade on a
refutation-charge whole-claim review whose verdict is refutation-failed is
the tier-1 acceptance. This grade is that acceptance for the frozen L496
statement field as of 2026-09-18T14:25:53Z. The card records tier 1 citing
this grade and asserts none of its own. No tier-2 assertion is made or
declined: the claim has no Lean declaration and this was not a fidelity
audit.

## 1. Contract check

Every required part is present and identifiable:

- Subject block: reviewer role and model, refutation charge, frozen revision
  (commit and clean-worktree confirmation), the extraction files read with
  their repository-relative paths, the law and `tools/` files read, the exact
  claim scope and convention, independent code location and rerun lines.
- Attacks: eleven numbered attacks with outcomes.
- Findings: seven numbered findings, each with severity and a load-bearing
  judgment.
- (a) Restatement preserving the rigs, horizons, encoding convention, per-j
  machine-fact framing, the b = -1 piece convention, n = 1 exclusion and the
  no-uniform-in-j scope.
- (b) Checklist verdicts: all seven canonical failure modes, all twelve
  named patterns, the Collatz-specific 2-adic item, and the two neighboring
  disciplines, each with an explicit verdict or "not applicable".
- (c) Three weakest steps re-derived.
- (d) Strongest attack explained with why it failed.
- (e) Dependencies: L21, L497, L498 with the frozen standing reading and
  the consumption mode of each; undeclared proof-cited claims: none.
- Verdict in full: refutation-failed.
- Limitations and Independence sections present.

Assignment defect check (item 2 of the assignment contents): the frozen
statement and proof consume L21 (mechanism attribution), L497 and L498
(definition of N_m). The scope sentences also mention L68 as "the L68/L21
pinned-table precedent"; that is a convention precedent, not a consumed
mathematical premise, so it is not an (e) citation and its omission from the
extraction is not an assignment defect. Resolved.

## 2. Independence check

The report discloses its read set (extraction folder, the two law pages,
`tools/__init__.py`, `tools/core/harness.py`, directory listings), states
that no tree search was run, no messages were exchanged, nothing was
delegated, and the worktree held the repository as it stood on
2026-09-18T14:25:53Z throughout. I checked the
content test: nothing in the report could only have come from excluded
material. The card's Standing paragraph (excluded) describes an earlier
pass by its three construction routes, Myhill-Nerode certificates, horizon
push to j = 20 and j = 14, 80-bit randoms and three planted mutations; none
of these appear in the report. The report's external facts (N3(20) = 27,328;
L21's (3, +1) scope; L497/L498's definition of N_m) are all in the supplied
premise statements. The reviewer's independent legs implement a route the
author's code does not use (orbit-simulated class data, bitwise 3-way
comparators on the full integer, no threshold folding, Hopcroft splitter
minimization) and import the author's modules only for the cross-comparison.
I also confirmed that the extraction's `_proof.md`, `evidence/main.py`,
`evidence/util/dfa.py` and `evidence/util/first_dip.py` are byte-identical
to the worktree copies as of 2026-09-18T14:25:53Z, and that the extraction's
`evidence/_index.md` is the worktree file with the `verify/` link row
removed, as the contract's cut requires. Independence: met.

## 3. Mathematical spot-check

I did not take the verdict on trust. What I ran and derived myself:

- **Author evidence rerun (verbatim lines, from the worktree):** `--quick`
  25 checks, `ALL CHECKS PASS`, exit 0; full 26 checks, `ALL CHECKS PASS`,
  exit 0 (4.2 s user on this machine). Matches the report's attack 1.
- **Reviewer legs rerun:** `survivors.py` exit 0, all agreements as
  reported; `indep_dfa.py` exit 0 with output identical to the saved
  `indep_dfa.log` except elapsed times (all three size tables reproduced,
  language equality and isomorphism with the author's automata at all 48
  levels, all-pairs disjointness, |B_18|min = 645, g and h vectors, 0
  oracle mismatches over 242,850 targeted tests); `c9_route2.py` exit 0;
  `c11_mechanism.py` output as quoted in attack 7 and finding 3.
- **Load-bearing step 1, the threshold algebra (my own derivation and
  code):** on the class of c mod 2^j, T^j(n) = (m^a n + rho)/2^j and
  T^j(n) < n iff d n > rho with d = 2^j - m^a, d != 0 for odd m. For d > 0
  the least solution is floor(rho/d) + 1 (the member n = rho/d, when
  integral, has T^j(n) = n and is correctly excluded; n = 1 at (3, +1),
  class 1 mod 4, d = rho = 1, is this case). For d < 0 and rho < 0 the
  greatest solution is ceil(rho/d) - 1 = (|rho| - 1) // |d|; the author's
  `-(rho // (-d)) - 1` is that value. My script recomputed (a, rho) from
  the recurrence rho_{i+1} = m^{v_i} rho_i + v_i b 2^i, checked the affine
  formula 2^j T^j(n) = m^a n + rho on members, and checked the dip predicate
  against direct simulation at the nearest class members around each
  threshold: 20,306 + 22,379 + 7,789 tests on the three rigs, 0 failures.
- **Load-bearing step 2, the C13 identity (my own derivation and code):**
  survival at i (m^{a_i} > 2^i) is the negation of d_i > 0; a class mod 2^k
  is never-dipped iff no level j <= k is its first drift-positive level;
  each of the g(j) fresh classes mod 2^j has 2^(k-j) extensions mod 2^k;
  so N_m(k) = 2^k - sum_{j <= k} g(j) 2^(k-j). I computed N_3(1..20) and
  N_5(1..12) by a DP over (level, ones-count) written from L497's
  definition: they equal the evidence literals `PUBLISHED_N3` and
  `PUBLISHED_N5` and give N_3(20) = 27,328, L21's stated value. I computed
  g by parity simulation of every class (not the author's lift recurrence)
  and the identity reproduces my DP counts at every k on all three rigs;
  g is identical for (3, +1) and (3, -1) and is positive exactly at the
  Beatty levels {1, 2, 4, 5, 7, 8, 10, 12, 13, 15, 16, 18} for m = 3 and
  {1, 3, 5, 7, 10, 12} for m = 5.
- **Size table, independent lower bounds:** using membership from orbit
  simulation alone (no automaton of anyone's), I counted distinct
  Myhill-Nerode residual signatures over prefixes of length <= 10-13 and
  extensions of length <= 7-9. The lower bound equals the statement's
  |F_j|min at (3, +1) j in {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14, 17},
  (3, -1) j in {1, ..., 11, 14, 17}, and (5, +1) j in {1, ..., 9, 11};
  no level gave a lower bound above the table. With the reviewer's
  independently constructed automata of exactly the table sizes accepting
  the language (language-equal to the author's, 0 oracle mismatches), the
  table values at those levels are pinned from both sides.
- **Other statement clauses:** first-dip levels realized by some n < 2^17
  are exactly the Beatty set on all three rigs (C11's nonempty direction by
  brute force; emptiness at the other levels is the machine decision the
  reviewer reproduced by a second construction); the recorded (3, +1)
  witnesses have sigma equal to their level and minimal bit length among
  n < 2^20; sigma(1) is undefined within 64 steps on every rig; the
  size-difference levels read off the two m = 3 tables are exactly
  {7, 10, 12, 13, 16, 18}.
- **Findings verified against the code:** finding 5 (C10c pairs at K = 18
  are (i, 18) for i in {1..10, 17} only) and finding 6 (the third mutation
  leg is `set(beatty) ^ {kb} != set(beatty)`, which cannot fail) read
  directly from `main.py`; finding 2 (no premise statement lists
  N_3(1..18) or N_5(1..12)) from the premise statements; finding 4 (h at
  (3, -1) is all ones only when a piece requires U >= 1; counting the
  vacuous bound n <= 0 of the class of n = 1 gives (2, 0, ..., 0)) by my own
  recomputation under both readings; finding 1 by rerunning the M10b
  planted copy: the live level-18 (3, +1) error at n = 131,311 (|F_18|
  becomes 573) fails only the (3, +1) size-table check and the |B_18| = 645
  line among the (3, +1) legs, as reported; the same rig-agnostic mutation
  also perturbs (3, -1) and is caught there by its C12 oracle, which does
  not change the finding's point about the (3, +1) top levels. M1 (the
  `+1` dropped from the ray threshold) fails C11 and C12 as reported.

On finding 4 I concur with the reviewer's judgment: the proof's own
classification ("otherwise it holds for no n >= 1 in the class") and the
Conventions paragraph's "finite-piece members (n <= U(c) ...)" make a bound
no positive integer can satisfy not dip content, and the proof's DC1
narrative ("pieces filling the staircase gaps", one fresh piece per
non-Beatty level) only makes sense under that reading. The clause is true
under it; the parenthetical should nonetheless say "a piece with U >= 1".

## 4. Verdict warrant

The frozen statement's clauses are all finite exact decisions or finite
tables, each reproduced by the reviewer's structurally different
construction and, at the levels I could reach, by my own lower bounds and
simulations. The seven findings concern evidence coverage (1, 2, 6),
exposition (3, 7) and wording precision (4, 5); none defeats a clause, and
the report's checklist verdicts are accurate item by item. The verdict
refutation-failed is warranted by what I checked. Grade: PASS.

## 5. Conditions and filing notes

1. **Dependency standing at filing.** L21, L497 and L498 must read status
   proved, tier at least 1, with no `standing: stale` mark in the live
   ledger when the acceptance is filed. As of 2026-09-18T14:25:53Z and at
   the main checkout's current tip (2026-09-18T19:46:23Z) all three read
   proved, tier 1, no stale mark. Recheck at filing; if any has changed,
   this grade's tier assertion is governed by that condition.
2. **Durable record.** File the report and the reviewer's independent legs
   (`survivors.py`, `indep_dfa.py`, `indep_dfa.log`, `c9_route2.py`,
   `c11_mechanism.py`, `compare_mutant.py`, `planted/M1 ... M10b`) with
   this grade under the card's `evidence/verify/`, with rerun instructions.
   Three scripts import the author's modules through the relative
   relative scratch extraction path; repoint them to
   the card's `evidence/` folder as mechanical path maintenance visible in
   version control, with no change to any check. Remove the machine-local
   scratch paths from the filed copies; identify the subject by date
   (2026-09-18T14:25:53Z) and paths only, with no per-file hashes; keep the
   reviewer and grader identified by role and model only.
3. **Card standing.** The card records the reviewer and grader by role and
   model, cites the report and this grade, quotes the verdict
   refutation-failed in full, and asserts no tier of its own beyond citing
   the grade; the front-matter tier is set to 1 by the integrator on that
   basis, the Roadmap item for tier 1 is reconciled, and any card sentence
   characterizing this review must match the report (verdict
   refutation-failed; seven low-severity findings, none load-bearing).
4. **Disclosure of findings.** Disclose the seven findings on the card or
   in the verify index as non-load-bearing. The suggested repairs (boundary
   probes or an exhaustive bound above 2^K in C12; computing N_m inside the
   evidence from L497's definition; "a piece with U >= 1" in the h
   parenthetical; an exact description of the C10c pair set; a mutation leg
   that can fail; softer wording for "whole pipeline" and "certify the
   semantics" in the proof) are separate changes. If the statement field or
   proof is edited after acceptance, the standing line must say that the
   current text is not the reviewed text of 2026-09-18T14:25:53Z.
5. **Scope of this grade.** The acceptance covers the frozen statement
   field as of 2026-09-18T14:25:53Z under the listed paths, the horizons K
   = 18/18/12 as the statement boundary, and nothing uniform in j.
   `evidence/verify/` and the earlier ungraded pass described in the card's
   Standing paragraph are outside the subject and confer nothing here.
