---
name: theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_149450573/grade
title: 'Grade of the L93 refutation-charge whole-claim review at 149450573'
desc: |
  Grade of the L93 refutation-charge whole-claim review at subject
  revision 149450573 by a separately spawned fresh-context session (Claude
  Fable 5.1): contract and independence checks with the content test, hand
  re-derivation of the (V1) step and (V3), reruns of the author evidence,
  the reviewer's leg and the six planted controls, and a complete
  residue-sweep check of its own; grade PASS, verdict refutation-failed
  accepted, tier 1 asserted with six conditions.
tags: []
sources: []
created: 2026-09-19T04:30:00Z
updated: 2026-09-19T04:30:00Z
---

# Grade of the L93 refutation-charge whole-claim review at 149450573

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Distinct from the author and from the reviewer; given only this assignment.

- **Report graded:** `report.md` in this folder
  (`collatz/theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_149450573/`;
  at grading the reviewer's scratch copy, since filed here with the path
  maintenance the filing page discloses)
  (reviewer: fresh-context session, Claude Fable 5.1; verdict as written
  **refutation-failed**).
- **Subject:** L93 (entry sequence realizer, stage 1) frozen at revision
  `149450573` (`1494505732f2ad072dd0a562aea861ce2a06fffc`), paths
  `collatz/theory/spine_potential/L93_entry_sequence_realizer/_index.md`
  (the `statement:` field with `depends_on: [L26]`, and the body paragraphs
  Conventions, The infinite boundary, Scope honesty), `.../_proof.md`,
  `.../evidence/_index.md` (extraction cut), `.../evidence/main.py`; premise
  L26's statement field and its `collatz/standing.md` row.
- **Grade: PASS.**
- **Tier asserted: 1.** Under `wiki/verification.md` (Independence and the
  assignment; Grading and claim standing) a PASS grade on a refutation-charge
  whole-claim review whose verdict is refutation-failed is the tier-1
  acceptance. The card records tier 1 citing this grade and asserts none of
  its own. No Lean declaration exists for L93, so tier 2 is not in question.

## 1. Contract check (every required part present)

Checked against `wiki/verification.md`, "Report contract -- void if any part
is missing", and "Independence and the assignment".

- Subject block: reviewer's role and model, independence facts, frozen
  revision (matches the worktree HEAD), repository-relative paths, exact
  claim scope and convention, independent reasoning and code location with
  rerun instructions, author-evidence rerun record. Present.
- Independence section: separation from authorship, allowed vs. actually
  read material, frozen subject unchanged, no excluded communication or
  search exposure. Present.
- (a) Restatement with quantifiers, scope conditions and convention. Present
  and faithful (checked clause by clause against the statement field and the
  three body paragraphs; it also records the map's one undefined odd point,
  which the statement omits).
- Attacks: 21 named attacks with outcomes. Present.
- Numbered findings with a severity scale: 10. Present.
- (b) Checklist verdicts: all 7 canonical failure modes, all 12 named
  patterns, and the Collatz-specific 2-adic conjugacy item each carry an
  explicit verdict (present / not present / not applicable / checked); the
  two neighbouring disciplines are addressed. Present, item by item.
- (c) Weakest steps: three re-derived ((V1) bijection step, (V3) at the run
  boundary, x_W's exact word). Present.
- (d) Strongest attack, with why it failed, plus the secondary attack on the
  dual-contract gloss and its degenerate witness. Present.
- (e) Dependencies: L26 read at proved, tier 1, no stale mark, with the
  frozen/live distinction disclosed; L37 and L62 identified as undeclared,
  unconsumed context. Present.
- Verdict written in full (refutation-failed). Present.
- Limitations. Present.
- Independence facts (closing). Present.

No part is missing; the report is not void.

## 2. Independence check

- Read set: the report discloses reading only the extraction folder, the two
  law pages (`wiki/verification.md`, `wiki/anatomy.md` "Tiers"), and, by
  inspecting imports rather than opening it, that `tools/` was unused. No
  card beyond the extracted paragraphs, no `evidence/verify/`, no research
  page, no earlier review or grade, no tree search. No delegation, no
  messages received. Identification by role and model only.
- Extraction fidelity (checked by me against the worktree at 149450573):
  `_proof.md` and `evidence/main.py` are byte-identical to the extraction
  copies; the statement field is identical to the card's front matter; the
  Conventions, infinite-boundary and Scope-honesty paragraphs appear
  verbatim; the extraction's `evidence/_index.md` omits exactly the
  `verify/` link row and the sentence recounting the `715492558` review, as
  the contract's cut requires. The frozen subject is what was read.
- Content test: I compared the report against the excluded card Standing
  and Roadmap text. Every witness and finding in the report is derivable
  from the extraction and from the reviewer's own systematic batteries: the
  `(3,-1), V = (1), x_W = 1` and `(-3,1), V = (1,2), x_W = 1` examples are in
  the Conventions paragraph; the gap-word variant `V = (2,1), gap (1)` is the
  natural third case of the card's own two-case sentence; the `(3,-1),
  V = (1,2), x_W = 5` cycle follows from `|2^3 - 3^2| = 1`. The one overlap
  with an earlier review's witness, the landing realized on `(3,-3)` with
  `V = (2,1)`, arises in the reviewer's code from its chosen `a + b = 0` map
  and a word used throughout its batteries, and the report carries none of
  that witness's particulars (no `n_0 = 53`, no `d = (2,3)`). Nothing in the
  report could only have come from excluded material, and no attack's
  direction follows the earlier records rather than the statement. Ruling:
  independence met; no exposure to rule on.

## 3. Mathematical check (not taken on trust)

Re-derivations of the two load-bearing steps, in my own words:

- **(V1) induction step.** On the exact-u' class C mod 2^{e'+1} the
  (L-1)-th odd iterate is n_{L-1} = (a^{L-1} n + rho)/2^{e'} with rho fixed
  by u' (one-block recurrence rho_{k+1} = a rho_k + b 2^{e_k}). Requiring
  v(n_{L-1}) = u_L is one condition on n_{L-1} mod 2^{u_L+1}, namely
  n_{L-1} = a^{-1}(2^{u_L} - b), an odd residue. The map n -> n_{L-1} sends
  the 2^{u_L} subclasses of C mod 2^{e'+u_L+1} to odd residues mod 2^{u_L+1};
  two subclasses differing by t 2^{e'+1+s} (t odd, 0 <= s < u_L) have images
  differing by t a^{L-1} 2^{1+s}, nonzero mod 2^{u_L+1}, so the map is
  injective, hence bijective by count, and exactly one subclass realizes u:
  one nonempty class mod 2^{e(u)+1}. The map's undefined odd point (when
  -b/a is an odd integer) has infinite first valuation and is automatically
  outside every nonempty-word class. This is the proof page's argument and it
  is correct for every odd a, b.
- **(V3) and its use at entry and exit.** With shared exact prefix of e
  evens, (V2) gives v2(y - x) = e + v2(n_j(y) - n_j(x)). If A < B (B may be
  infinite), a n_j(y) + b = 2^A (mod 2^{A+1}) and a n_j(x) + b = 0
  (mod 2^{A+1}); subtracting, a (n_j(y) - n_j(x)) = 2^A (mod 2^{A+1}), and a
  is odd, so the valuation is exactly A = min(A, B). At block p_i the orbit
  reads V^{m_i} then c = v_1 + 1 while x_W reads V^{m_i} then v_1 (phase 0),
  so the entry depth is exactly m_i sigma + v_1 for i < N; the ENTRY bound
  needs only (V1) uniqueness (both realize V^{m_i} exactly) and
  m_i sigma >= d_i from the ceiling. At block q_i the shared prefix is empty
  and the depth is min(v_1 + 1, v_1) = v_1 exactly. An interior landing
  x_{p_i} = x_W is impossible (x_W's stream never reads c), so every
  interior exactness is a genuine equality of finite valuations; the last
  entry is finite unless x_{p_N} = x_W, exactly as the statement says.

Computations (exact arithmetic; my script takes a route distinct from the
author's block-lifting constructor and from the reviewer's closed-form
congruence solver: a complete sweep of every odd residue mod 2^{e(u)+1},
x_W recovered both as the card's rational and as the 2-adic limit of the
nested V^m class residues, clauses measured on Fractions):

- Author evidence rerun in place at 149450573: `python3 main.py --quick`
  and `python3 main.py` both exit 0, first lines `V1 class battery: PASS (16
  (3,1)-words + cousin words)` / `... (43 ...)`, last line `L93 evidence: ALL
  CHECKS PASS`; the worktree stayed clean.
- Reviewer's `independent_checks.py` rerun: exit 0, `independent checks: ALL
  PASS` with the counts the report states (810 / 516 / 668 / 1845 / 21642 /
  1734 items; 13 landings). Reviewer's planted controls rerun from a copy in
  my scratch: the original exits 0 and each of the six mutations exits 1.
- My `grader_check.py` (path below): 528 (map, word) complete residue
  sweeps on 12 maps including a < 0, a + b = 0 and |a| = 1, exactly one
  class each, with far and negative representatives; 72 (map, word) pairs
  where the rational x_W is congruent to the V^m class residue mod
  2^{m sigma + 1} for m = 1, 2, 3, is an odd unit, has word V forever, and
  obeys the a > 0 sign sentence; 459 (V2)/(V3) class pairs including an
  infinite B on Syr_{3,-3}; 6555 (member, entry) realizer items on 10 maps,
  8 words and 10 schedules (integer, zero, non-integer, d_1 <= v_1,
  sigma-divisible, N = 1..4) with five members per class including negative
  ones, every ENTRY bound, interior exactness, EXIT exactness, ordering,
  conditional last-entry exactness and positivity clause holding; the card's
  gap example reproduces (entry 8, exit 2); the report's finding-2 example
  reproduces (entry 7, exit 1); the landing cases `(3,-3), V = (2,1),
  d = (2,3)` (n_0 = 53, x_{p_2} = 21 = x_W) and `(3,-1), V = (1), d = (3,)`
  (n_0 = 1 = x_W) show the orbit following W forever with every earlier
  clause exact; no expanding word exists for |a| = 1, and the padded
  construction places an expanding periodic point in every odd class mod
  2^k, k <= 8, on (5,1), (-3,1) and (3,-1). Exit 0, `grader spot-check: ALL
  PASS`.

Rulings on the findings (I agree with the reviewer's severities):

- Finding 1 (depth domain): for d_i <= -sigma the word V^{m_i} is
  undefined, so the statement is ill-formed, not false, on inputs that are
  not depths (a 2-adic depth is nonnegative); for -sigma < d_i <= 0 every
  clause holds. Wording only. It is a `statement:` field matter, so it stays
  a Roadmap item (see condition 5); it does not affect the verdict.
- Finding 3 (divergence gloss): the infinite-boundary paragraph itself fixes
  the exact reading ("an orbit with unbounded re-entry depth"), which is
  true; the degenerate generalized-gap witness (an integer x_W in the
  intersection) refutes only a stronger gloss the card does not state. Not
  a false clause.
- Finding 4 (Conventions' "Expanding words exist inside every residue
  class"): false as a map-generic sentence for |a| = 1 (no word is
  expanding), true for |a| >= 3 by the padding construction; the sentence is
  labeled existence context, not load-bearing, cites L62, and is consumed by
  no step. A wording defect outside the `statement:` field; condition 4
  repairs it without disturbing the acceptance.
- Finding 5 (L26 not consumed): confirmed; the proof derives the affine
  window form inline for general odd (a, b). L26 stands at tier 1 anyway.
- Finding 6 (docstring coverage overstated): confirmed against `leg_v1`;
  condition 3 corrects it.
- Finding 7 (mutation leg (a) decorative): confirmed. It is a harness
  self-test, vouches for no clause, and legs 1-4 each have failing inputs
  (the planted controls show six caught mutations), so no demotion of the
  claim follows; it remains the open Roadmap item.
- Finding 8 (realizer legs (3,1)-only): confirmed; the proof, not the
  harness, warrants the general statement, and the review's and my own
  batteries supply the off-(3,1) coverage now retained with the record.
- Findings 2, 9, 10: confirmed as wording or observation.

Verdict warranted: every clause of the frozen statement field and of the
three body paragraphs re-derives or reproduces; no counterexample exists in
the reviewer's 16-map battery or in my independent 10-map battery; the
proof's load-bearing steps are correct for all odd a, b. The verdict
**refutation-failed** is warranted by what I checked.

## 4. Dependency standing

L26 (`depends_on`, the only declared premise): proved, tier 1, Lean
`Collatz.L26.claim`, no `standing: stale` mark, in `collatz/standing.md` at
149450573 and in the live ledger of the main checkout, which at grading
stands at the same revision `149450573`. Its statement field does not state
the affine window form the proof attributes to "L26's (B2)"; the proof
derives that form inline and completely, so L26 is attribution, not a
load-bearing premise. L37 and L62 are terminology and context, cited without
declaration and consumed by no step. (e) is met.

## 5. Conditions

1. **Durable filing.** File the record under
   `collatz/theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_149450573/`:
   the report, this grade, the reviewer's `independent_checks.py` and
   `planted_controls.py` with the six mutations as diffs against the frozen
   `evidence/main.py` and their exit codes, and the grader's check
   `grader_check.py` (at grading in the grader's scratch folder outside
   the repository; filed beside this grade), with the outputs
   captured at filing. Scratch-only code does not meet the recomputation
   requirement. The filing page identifies the subject by revision
   `149450573` and repository-relative paths, names the reviewer and the
   grader by role and model only, and carries no session, seat or harness
   names (scratch paths in the report and in this grade are replaced by the
   filed paths).
2. **Dependency reading at filing.** Confirm L26 still reads proved, tier 1,
   no stale mark in the live ledger when the record lands; this grade is
   written on that reading (frozen and live identical at grading). Should
   L26 later fall to tier 0 for want of a record rather than by refutation,
   the acceptance stays in force and the card discloses it; L26 is in any
   case not load-bearing for L93.
3. **Correction outside the `statement:` field, `evidence/main.py`
   docstring item 1** (reproducibility notes are claims): replace the words
   "for the Syracuse map\n   (3, 1) and -- map-genericity -- the cousin maps
   (3, -1) and\n   (5, 1) --" with "for the Syracuse map\n   (3, 1), and --
   map-genericity -- six short words (three under\n   --quick) for each
   cousin map (3, -1) and (5, 1) --", so the sentence matches `leg_v1`; no
   code changes; both modes must still exit 0 printing the frozen lines.
   Disclose on the card's Standing as the place where the current text
   differs from the reviewed text. Made exactly so, it leaves the acceptance
   in force.
4. **Correction outside the `statement:` field, Conventions paragraph:**
   prepend "For |a| >= 3, " to the sentence "Expanding words exist inside
   every residue class (supplied by L62's word constructions; existence
   context only, not load-bearing here)." (the rest of the sentence
   unchanged), since no word is expanding for |a| = 1. Disclose on the card's
   Standing likewise. Made exactly so, it leaves the acceptance in force.
5. **No change to the `statement:` field.** The acceptance covers the frozen
   statement bytes at 149450573. Any edit to the statement field, including
   pinning the depths d_i to nonnegative values (finding 1), makes a new
   frozen subject that this record does not warrant; leave it on the
   Roadmap with the other findings items (finding 2's g_1 < v_1 case may be
   added to the infinite-boundary paragraph as a non-statement correction if
   the integrator chooses, disclosed likewise; it is not required).
6. **Card standing.** The card records **tier 1** citing this grade and
   asserts none of its own; its Standing names the reviewer and the grader
   by role and model, quotes the verdict in full, and reconciles the
   Roadmap's tier-1 item. Nothing was refuted, so consumers (L112, L329,
   L335) need no stale mark; the fragment-survival prose on the card stays
   as is.
