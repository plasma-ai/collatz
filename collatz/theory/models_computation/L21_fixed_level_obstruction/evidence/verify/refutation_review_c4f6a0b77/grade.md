---
name: theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/grade
title: L21 grade
desc: |
  Grade of the L21 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence checks,
  reruns of the author evidence, the reviewer's legs and planted controls, and
  the grader's own pure-Python check of the claim; grade PASS, tier 1 for L21
  at c4f6a0b77 under four filing conditions (the realization witness on the
  proof page, L20 confirmed tier 1 at filing, the record filed with
  repository-relative paths, the card reconciled), no tier 2.
tags: []
sources: []
created: 2026-09-18T13:45:00Z
updated: 2026-09-18T13:45:00Z
---

# L21 grade

***

- **Grader:** separately spawned fresh-context session, Claude Fable 5.1.
- **Report graded:** `report.md` in this folder
  (`collatz/theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/report.md`;
  refutation-charge whole-claim review; verdict refutation-failed).
- **Subject:** L21 frozen at revision `c4f6a0b77`
  (`c4f6a0b771395d71e2b878808c0170387a44842f`), read in a read-only worktree
  of that revision, which resolves `HEAD` to that commit with a clean status
  before and after every rerun below.
  Repository-relative paths:
  `collatz/theory/models_computation/L21_fixed_level_obstruction/_index.md`
  (statement field, Conventions and Scope paragraphs),
  `.../L21_fixed_level_obstruction/_proof.md`,
  `.../L21_fixed_level_obstruction/evidence/_index.md`,
  `.../L21_fixed_level_obstruction/evidence/main.py`,
  `collatz/theory/models_computation/L20_dk_exactly_regular/_index.md`
  (statement field, premise), `collatz/standing.md` rows L20 and L21.
- **Review kind:** refutation-charge review of the whole statement, proof and
  author evidence. No Lean declaration exists for L21 at this revision, so this
  is not a fidelity audit and tier 2 is not in question.

## Grade: PASS

## Tier asserted: 1

Under `wiki/verification.md` (Independence and the assignment; Grading and
claim standing) and `wiki/anatomy.md` (Tiers), a PASS grade on a
refutation-charge whole-claim review whose verdict is refutation-failed is the
tier-1 acceptance. This grade is that acceptance, subject to the filing
conditions in section 6. The card records the tier citing this grade and
asserts none of its own.

## 1. Contract check

Every required part is present and identifiable in the report:

- **Subject block** (report lines 3-63): reviewer role and model, independence
  facts, frozen revision (short and full hash, worktree, clean status), the
  extraction folder and the repository-relative paths it was taken from, the
  exact claim scope and convention (all three clauses, the Scope sentences
  inside the field, the map tag, the Conventions paragraph, the card-body
  Scope paragraph), the read set, the not-read list, reviewer code location
  with rerun instructions, and the verbatim author-evidence rerun with exit
  codes, check counts and timings.
- **(a) Restatement** (lines 65-102): all quantifiers, the never-dipped
  definition with its range issue flagged, the consequence sentence, both
  anchors with truncations, both directions of "exactly", the threshold form,
  the n = 1 realization, and the Scope sentences.
- **Attacks** (lines 104-216): thirteen numbered attacks with outcomes.
- **Numbered findings** (lines 218-282): six, each with severity and whether
  load-bearing; a closing sentence that none refutes a clause.
- **(b) Checklist verdicts** (lines 284-348): item-by-item verdicts on all
  seven canonical failure modes, all eleven named patterns, the
  Collatz-specific 2-adic item, and a sentence on the two neighboring
  disciplines. "Verifier quotations" is correctly marked outside the blind
  reviewer's subject; that check is the grader's and is made in section 4
  below.
- **(c) Weakest steps** (lines 350-371): three re-derivations (dip law with
  the b = 1 and equality cases, threshold form, realization of every Beatty
  level).
- **(d) Strongest attack** (lines 373-389).
- **(e) Dependencies** (lines 391-407): the `depends_on` row, the reading used
  (frozen standing at c4f6a0b77), use-versus-statement classification, and the
  context-only mentions.
- **Verdict** (lines 409-417): refutation-failed, spelled in full.
- **Limitations** (lines 419-443): seven, including the exact computational
  ranges of every finite run.
- **Independence** (lines 445-467): separation from authorship, material
  allowed and read, subject unchanged, no excluded communication or search
  exposure, code location.

No part is missing. The report is not void.

## 2. Independence check

- **Disclosures.** The reviewer states it read only the six extraction files,
  `wiki/verification.md`, the `## Tiers` section of `wiki/anatomy.md` (lines
  275-325, which does bracket the section: heading at line 280, next heading
  at line 323), and seven files of the shared `tools/` package that the
  evidence imports, plus directory listings of `tools/`. The two searches run
  were confined to `wiki/anatomy.md` and `tools/`. No messages received,
  nothing delegated. Reading `tools/` is necessary to execute and audit the
  author's evidence and exposes no claim, research or review content; I
  checked the listed modules and they hold only map, word, orbit and harness
  code.
- **Content test.** Nothing in the report could only have come from excluded
  material. Every citation of another claim (L20, L22, L492, L493) traces to a
  sentence in the extraction (statement Scope sentences, card-body Scope
  paragraph, `_proof.md` lines 29, 93 and 104, `premises/L20_statement.md`,
  `standing_rows.md`). The report says L20's proof page was not opened and
  re-derives the cited facts instead; the re-derivations use only material in
  the extraction. The numerical content (the N3(1..20) sequence, FD(j) table,
  the 791 and 142 class counts, the 0-of-791 straddle observation) is produced
  by the reviewer's retained scripts, which I reran.
- **Frozen subject unchanged.** I diffed the extraction against the worktree
  at c4f6a0b77: `_proof.md`, `evidence/main.py` and `evidence/_index.md` are
  byte-identical; the statement field, Conventions paragraph and Scope
  paragraph in `statement.md` are identical to the card's text; the L20
  statement in `premises/L20_statement.md` is identical to the L20 card's
  statement field; `standing_rows.md` matches `collatz/standing.md` rows L20
  and L21 at that revision. The extraction was not modified by the reviewer
  (mutants live only under `work/mutants/`, confirmed by listing and by
  diffing one mutant against the frozen `main.py`).
- **Attribution.** The report identifies the reviewer by role and model only;
  no person, seat, session or harness name appears in the prose. The
  scratch paths it cites are machine-local and must be replaced by
  repository-relative paths when the record is filed (condition 6.3); this is
  mechanical path maintenance, not an independence defect.

Independence facts are met.

## 3. Mathematical check (not taken on trust)

Reran and re-derived myself; every run exits 0.

- **Author evidence, verbatim from committed bytes in the frozen worktree:**
  `--quick` 14 checks `ALL CHECKS PASS`, exit 0 (0.07 s user); full 17 checks
  `ALL CHECKS PASS`, exit 0 (0.07 s user). Matches the report and the evidence
  page's reproducibility claim.
- **Reviewer's retained legs:** `dip_law.py`, `threshold.py`,
  `indep_counts.py`, `extra_checks.py` each print `ALL PASS` and exit 0 on
  Python 3.13.12 with numpy 2.5.1. Their printed values match the report's
  (N3(1..20) sequence, N3(40) = 6,402,835,000, 142 first-dip classes to
  j = 14, 734 never-dipped residues mod 2^14, 791 classes to j = 16 with N_p a
  member of 0 of them, (3, -1) count 2114 = 2114 with 0 residues never-dipped
  under both maps).
- **Planted controls, rerun in place from the retained mutant copies:**
  control exit 0; m1 (anchor 27329) caught, 2 FAIL legs; m4 (survival at
  j + 1) caught, 9 FAIL legs; m5 (threshold rho // d) caught by the straddle
  leg; m6 (threshold rho // d + 2) uncaught, exit 0; m8 (shifted Beatty
  check) caught; m9 (DFS parent-level survival) caught. Exactly as reported.
- **Grader's own independent script** (pure Python, no repository imports,
  iterates the actual map T; filed in this folder as `grader_check.py`,
  exit 0):
  - Step 1 anchors: a backward memoized recursion gives N3(20) = 27,328 and
    N3(40) = 6,402,835,000; a brute-force census over all 2^k classes for
    every k <= 14, walking each class's representative through T and testing
    3^{a_j} > 2^j for 1 <= j <= k, agrees with the recursion at every k;
    N3(k) >= 1 for all k <= 40; exact truncations
    floor(27328 * 10^8 / 2^20) = 2606201 and
    floor(6402835000 * 10^8 / 2^40) = 582334; 27328/2^20 = 427/16384 =
    0.02606201171875 exactly.
  - Step 2 dip law, exhaustive over states (j, a) for j <= 300: append-1 from
    a surviving parent never dips; append-0 dips only when
    2^{j-1} <= 3^a < 2^j with at most one a per level; the equality
    2^{j-1} = 3^a occurs only at (a, j) = (0, 1); the set of dipping levels
    equals {bit_length(3^a)}; the listed prefix {1, 2, 4, ..., 29} equals
    bit_length(3^a) for a = 0..18. Hand re-derivation: survival through j - 1
    gives 3^a > 2^{j-1} strictly for j >= 2, so 3^{a+1} > 3 * 2^{j-1} > 2^j;
    3^a odd and 2^{j-1} even for j >= 2 kills equality; ratio 3 > 2 gives one
    a per octave.
  - Realization direction (the reviewer's Finding 2 witness): for a >= 0 and
    j = bit_length(3^a), the word 1^a 0^{j-1-a} survives levels 1..j-1 and
    dips on appending 0 at j. Re-derived by hand (prefix ones-counts
    min(i, a); for i <= a, 3^i > 2^i; for a < i <= j - 1,
    3^a >= 2^{j-1} >= 2^i with equality excluded by parity; 3^a < 2^j at j)
    and checked for all a <= 1500.
  - Step 3 threshold form on all 57 first-dip classes to j = 12: for members
    around N_p and the first twelve members of each class, T^j(n) computed by
    iterating T satisfies T^j(n) < n iff n >= floor(rho_p/d_p) + 1; the
    affine identity holds exactly; T^i(n) > n for every i < j; d_p > 0. Hand
    algebra: T^j(n) - n = (rho_p - d_p n)/2^j, so T^j(n) < n iff d_p n > rho_p
    iff n >= floor(rho_p/d_p) + 1 for integers with d_p >= 1, rho_p >= 0. The
    only tight member found is n = 1, whose data (word (1, 0), a = 1, rho = 1,
    d = 1, T^2(1) = 1, orbit 1, 2, 1, 2) I recomputed.
  - Consequence sentence of (i): every tested member of every never-dipped
    class mod 2^12 has T^j(n) > n for all j <= 12.
  - Finding 1 boundary: 3^0 > 2^0 is false, confirming the literal j = 0
    reading is unsatisfiable and the operative reading is 1 <= j <= k.
- **Cited L20 material (grader is not blind):** L20's proof page at c4f6a0b77
  carries Step 0 (affine identity and Terras bijection) and Step 1 (threshold
  form n d_p > rho_p, N_p = floor(rho_p/d_p) + 1 for d_p > 0 with rho_p >= 0),
  exactly what `_proof.md` lines 29 and 93 cite. L20 stands at tier 1 with a
  retained graded record (`evidence/verify/refutation_review_01e88d5a0/`).

The verdict refutation-failed is warranted by what I checked: no clause of
the statement field, Conventions paragraph or Scope paragraph is false.

## 4. Rulings on the findings

- **Finding 1 (range boundary, "every j <= k").** Real wording imprecision;
  not a false statement. The statement's own gloss "(equivalently chi(n) > k
  for every member n)", the proof's Step 1 ("for all j >= 1") and the
  evidence's DP (levels start at j = 1) all fix the reading 1 <= j <= k, under
  which every clause holds. Recommended edit, not a condition of this grade.
- **Finding 2 (realization direction argued only "in the computed range").**
  Real gap in the proof page: the statement's "exactly" is a set equality, and
  `_proof.md` lines 83-85 support the converse containment by finite
  verification only. This is the checklist item "finite verification cited as
  more than base-case coverage", filed as the contract requires. The proof
  page qualifies its parenthesis honestly ("in the computed range"), the
  statement is true, and the reviewer closed the gap with an elementary
  witness valid for all a >= 0, which I re-derived independently. The claim
  survived the refutation charge; the argument for the statement is complete
  once the witness is on the page. I make its inclusion a filing condition
  (6.1) rather than a reason to withhold: the closure is two lines, is
  retained in the report, and changes no clause of the statement.
- **Findings 3 and 4 (straddle-leg resolution; decorative legs).** Confirmed by
  my mutant reruns (m6 uncaught, m5 caught). Informational; the exact
  threshold rests on the algebra, which needs no computation. No condition.
- **Finding 5 (mention classification).** Agreed. L20 is the one consumed
  premise; L22, L492, L493 are context only.
- **Finding 6 (evidence index placeholder).** Cosmetic; recommended edit.
- **Verifier quotations (grader's check).** The card's Standing paragraph at
  c4f6a0b77 describes an earlier fresh-context review and states that no
  report, grade or record of it is retained and that it warrants no tier. That
  sentence is accurate and honest at this revision. At filing the Standing
  paragraph and the open Roadmap item "Tier 1: needs a record filed under
  `evidence/verify/`" must be reconciled to cite this report and grade
  (condition 6.4).

## 5. Dependency standing

`depends_on: [L20]`. At c4f6a0b77, `collatz/standing.md` reads
`| L20 | dk exactly regular | models_computation | proved | 1 |  |`: tier 1,
no `standing: stale` mark; the L20 card's front matter reads `tier: 1` and its
`evidence/verify/` folder holds the graded record the tier cites. The
consumed material (Terras bijection, threshold form) is classical and was
re-derived in the report and by me, so (e) is met under either classification
(consumed premise or definitional-plus-elementary). The reading used is the
live standing at c4f6a0b77; condition 6.2 asks the integrator to confirm it is
unchanged at filing.

## 6. Conditions at filing

1. **Close Finding 2 on the proof page.** Replace the parenthesis at
   `_proof.md` lines 84-85 with the general realization witness (the word
   1^a 0^{j-1-a} with j = bit_length(3^a), as in report section (c) item 3),
   and let the card's standing line disclose that the current proof text
   differs from the reviewed text at c4f6a0b77 by this post-review addition.
   Optionally apply the Finding 1 wording edit ("for every 1 <= j <= k" in the
   statement field and `_proof.md` line 31) and fill the Finding 6 placeholder
   in the same change, each disclosed the same way.
2. **Confirm L20 in the live ledger at filing:** tier at least 1, no stale
   mark. If that has changed, this grade is governed by the rule in
   `wiki/verification.md` "Grading and claim standing" for a premise that
   later falls.
3. **File the record under
   `collatz/theory/models_computation/L21_fixed_level_obstruction/evidence/verify/`**
   with the report, this grade, and the reviewer's runnable legs
   (`indep_counts.py`, `dip_law.py`, `threshold.py`, `extra_checks.py`,
   `planted_control.sh` with its mutation list). Replace the machine-local
   scratch and worktree paths in the report and in `planted_control.sh`
   (lines 7-9) with repository-relative paths so every leg runs from an
   ordinary clone; state that `indep_counts.py` Route A and `extra_checks.py`
   need numpy. Keep the subject revision, paths, scope, dates and verdict
   unchanged; keep role-and-model attribution only.
4. **Reconcile the card:** record tier 1 citing this grade (the card asserts no
   tier of its own), name the reviewer and grader by role and model, close the
   Roadmap item for the missing record, and rewrite the Standing paragraph's
   account of the earlier unrecorded review so that the filed record is the
   one cited. Regenerate the ledger and standing views; run the repository
   gate.

No condition concerns the truth of the statement; each concerns the durable
record and the completeness of the proof page's text.

## Grader independence facts

Separately spawned fresh-context session, Claude Fable 5.1; not the author of
L21 or L20, not a collaborator on either, and not the reviewer; given only this
grading assignment. Read: the report, the six extraction files, the frozen
worktree's L21 card, proof and evidence, the L20 card front matter and proof
page Steps 0-1, the L20 `evidence/verify/_index.md`, `collatz/standing.md` and
the L20 and L21 ledger rows, `wiki/verification.md` in full, `wiki/anatomy.md`
lines 270-330, the `tools` modules the evidence imports, and the reviewer's
retained scripts and mutant copies. Wrote nothing under the worktree, the
main checkout, the extraction or the reviewer's folder; the only files written
are this grade and the grader's check script named above. Received no
messages; delegated nothing.
