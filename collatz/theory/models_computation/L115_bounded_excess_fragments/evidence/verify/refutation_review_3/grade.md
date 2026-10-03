---
name: theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/grade
title: L115 — grade of the cycle-3 refutation-charge review
desc: |
  Grade of the third L115 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence checks
  (the extraction exposure ruled immaterial), exact re-derivations of the
  chaining step, the crossing, the share collapse and all sixteen cells,
  reruns of the author evidence and the reviewer legs; grade PASS, tier 1
  for L115 as of 2026-09-18T04:19:12Z effective only once L47, L497 and L498
  stand at tier 1 with no stale mark, promoted before L115.
tags: []
sources: []
created: 2026-09-18T07:10:00Z
updated: 2026-09-18T07:10:00Z
---

# L115 — grade of the cycle-3 refutation-charge review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Distinct from the author and from the reviewer; spawned with only this
assignment; read the two law pages, the report, the frozen subject as of
2026-09-18T04:19:12Z (via `git show`, never the working tree), the
extraction folder the report names, and the reviewer's scratch legs.
Nothing under the read-only worktree or the main checkout was edited.

- **Report graded:** `report.md` in this folder
  (`collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/report.md`;
  cycle 3; reviewer: fresh-context session, Claude Fable 5.1).
- **Subject:** the tree as it stood on 2026-09-18T04:19:12Z, paths under
  `collatz/theory/models_computation/L115_bounded_excess_fragments/`:
  `_index.md` statement field (lines 15–98) and Conventions paragraph
  (lines 147–166), `_proof.md`, `evidence/_index.md`, `evidence/main.py`,
  `evidence/util/fragments.py`; premise statement fields of L47, L497, L498 at
  the same revision; `collatz/standing.md` rows for L47, L115, L497, L498.
  The review worktree now holds the repository as it stood on
  2026-09-18T05:42:56Z; the L115 folder was unchanged between the trees of
  2026-09-18T04:19:12Z and 2026-09-18T05:42:56Z, so the subject bytes are
  unchanged there.
- **Verdict graded:** refutation-failed.

## Grade

**PASS.**

## Tier

**Tier 1 is asserted for L115 as of 2026-09-18T04:19:12Z, effective only under
the accepted-together ordering condition below.** Under the current reading it
is not in force and L115 stays at tier 0 with this PASS-graded record filed.
No tier 2: no Lean declaration exists for L115 (the card records kernel status
none), and the clean-checkout Lean gate condition belongs to fidelity audits,
not to a refutation review.

Under `wiki/verification.md` (Independence and the assignment), a PASS on a
refutation-charge whole-claim review whose verdict is refutation-failed is the
tier-1 acceptance: the card records tier 1 citing this grade and asserts none
of its own.

## 1. Contract check — every part present

| Part | Present | Where in the report |
|---|---|---|
| Subject block: role, independence facts, frozen revision, repository-relative paths, claim scope and convention, code location and rerun instructions | yes | Subject |
| Independence section: separation, material allowed and read, subject unchanged, exposure disclosure | yes | Independence |
| (a) Restatement with quantifiers, scope conditions, convention | yes | (a) |
| (b) Item-by-item checklist verdicts: 7 canonical modes, 12 named patterns, the Collatz-specific 2-adic item, the two neighbouring disciplines | yes | (b) — all 20 items have an explicit verdict or an explicit "not applicable" |
| (c) Weakest steps re-derived (up to three) | yes | (c) — three steps |
| (d) Strongest attack and why it failed | yes | (d) |
| (e) Dependencies with the reading used, under both current and pending standing | yes | (e) |
| Attacks exhibited, with per-attack disjointness from cycles 1 and 2 | yes | Attacks A1–A9 |
| Numbered findings | yes | Findings 1–7 |
| Verdict spelled in full | yes | "refutation-failed" |
| Limitations | yes | Limitations |
| Independence facts recap | yes | last section |

No part is missing. The second-cycle requirement (structurally different
attacks, disjointness explained) is met for a third cycle: A1 derives the block
family from the two-sided mechanical word with no sorting or factor scan; A2
uses dense matrix products; A4 uses a whole-census vectorization at deeper
horizons; A5b instantiates (iii)'s existence clause at J = J1 from the exact
cocycle to level 36,818, which no prior cycle did.

## 2. Independence check

**Disclosures.** The reviewer reports: fresh context; no authorship or
collaboration; no messages sent or received; no delegation; no tree search;
read only the extraction folder, `tools/__init__.py`, `tools/core/harness.py`,
`wiki/verification.md` and the Tiers section of `wiki/anatomy.md`.

**Exposure, verified.** The reviewer disclosed that the extraction file
`statement.md` carried, after the statement field and Conventions paragraph,
the card body's Standing, Roadmap and Research sections. I confirmed this in
the extraction folder: `statement.md` (285 lines) holds the statement (lines
5–89), Conventions (91–112), and then Area frame (113), How to verify (118),
Standing (132–229), Roadmap (230–281) and Research (282–285). This is an
extraction defect, not a reviewer action; the reviewer read the file in one
pass and disclosed the exposure immediately, in the report, as the contract
requires.

**Resolution.** I judge the exposure immaterial to independence and accept the
report, for these reasons, each checked against the exposed text:

1. The review-history part of Standing (cycle 1 refuted-as-stated on (ii)
   over num/den > 2 with its witness; cycle 2 refutation-failed, graded
   WITHHELD on (e); the surface repairs) is the content a third-cycle
   assignment must convey anyway — the contract's explicit exception for
   prior-cycle attacks — and the report says the assignment already listed the
   prior attack routes including the successful one. The exact cycle-1
   witness (num/den = 3, k = 1) is also written in the frozen `_proof.md`
   ("without it the step can fail: for num/den = 3 at k = 1 ..."), which was in
   the read set.
2. The dependency-standing narrative duplicates `standing_rows.md`, which was
   in the read set.
3. The one excluded-class item — the author's description of an unfiled
   verification pass — restates facts the frozen evidence program (in the read
   set) itself asserts and computes (513/257 blocks, sixteen cells,
   P(18409)/P(18408), the k = 40 ledger, the balanced ray), plus one item the
   read set does not contain: an L = 1024 probe of the undecided zone
   E in {7, ..., 11}. That zone is exactly where the statement asserts nothing;
   the report never mentions L = 1024, and no attack, finding or derivation
   touches it.
4. Content test: nothing in the report could only have come from the exposed
   sections. Every attack is traceable to the statement, proof, evidence and
   premise statements: A1–A2 are new constructions at L = 512/256; A3–A6 are
   the reviewer's own DP, census, crossing and transfer-matrix legs; A7 mutates
   the frozen evidence; A8–A9 read the frozen statement and evidence index.
   Finding 2 (the literal falsity of "Nothing is asserted for E in {7,...,11}")
   follows from clause (ii)'s E = 7 and E = 8 cells against clause (iii)'s
   last sentences, all inside the statement field.
5. The report is adversarial in substance, not a countersign: seven findings
   including one literally false scope sentence and one unproved remark in the
   proof, eight planted mutations, and nine attacks with named failing inputs.

The exposure is recorded on the filed record as an independence fact (see
condition 2). The extraction procedure must be corrected before any further
blind review of any claim (condition 4).

**Other independence facts.** The frozen commit resolves. I byte-compared all
subject files, including the two the reviewer could not (the assignment forbade
opening the card): `_proof.md`, `evidence/_index.md`, `evidence/main.py` and
`evidence/util/fragments.py` in the extraction are identical to
`<path>` as it stood on 2026-09-18T04:19:12Z; the extraction's statement
section equals the card's statement field at lines 15–98 (after the two-space
YAML dedent, the only difference being a blank separator line) and its
Conventions section equals lines 147–166 verbatim. The three premise files
carry the statement fields of L47, L497 and L498 as of 2026-09-18T04:19:12Z.
The report names no person, seat, session or harness.

## 3. Mathematical check — not taken on trust

**Author evidence rerun** from an extraction of the tree as it stood on
2026-09-18T04:19:12Z of the evidence folder and `tools/` into scratch (the
worktree untouched): `python3 main.py --quick` →
`ALL CHECKS PASS (20 checks)`, exit 0, 0.22 s; `python3 main.py` →
`ALL CHECKS PASS (37 checks)`, exit 0, 2.25 s. Both match
the card's and `evidence/_index.md`'s reproducibility lines and the report's
Subject block.

**Grader's own re-derivations** (`grader_spot.py`, exact integer and Fraction
arithmetic, written from the statement and proof text without importing the
evidence builders; kept beside this grade):

1. *The (ii) chaining step — the most load-bearing step of the repaired
   clause.* With k − 1 = tL + r, 0 ≤ r < L: S_E(k) ≤ maxcol^t · S_E(1 + r) ≤
   maxcol^t · 2^r < (num/den)^(tL) 2^r, and the target (num/den)^k
   (2 den/num)^L exceeds this by the exact factor 2 · (2 den/num)^(L−1−r), which
   is ≥ 2 iff num/den ≤ 2. Checked as exact rational identities for L = 512
   and 256 at r ∈ {0, 1, L/2, L − 1} and num/den ∈ {2, 39/20, 7/4, 243/128};
   the num/den = 3, k = 1 failure of the pre-repair clause reproduces
   (3 · (2/3)^512 < 1 = S_E(1)). The lower step needs only num/den > 1 and
   S_E(1 + r) ≥ 1 (the balanced ray), then (num/den)^(k−1−r) ≥ (num/den)^(k−L)
   since r ≤ L − 1. Both directions and the bracket
   mincol · S_E(j) ≤ S_E(j + L) ≤ maxcol · S_E(j) (1^T W g = Σ_e colsum_e g(e)
   with g ≥ 0, the window in B by L497(i)) are as the proof states.
2. *The (iii) crossing and share collapse.* P(18409) and P(18410) hold and
   P(18408) and P(18000) fail, computed as the integer inequality
   19^J 10^512 500^(2J) ≥ 2 · 20^J 19^512 483^(2J); the rational form
   c u^J ≥ 2 vhat^(2J) agrees with the integer form at J = 18408, 18409, 18410;
   the step ratio 19 · 500² = 4,750,000 > 4,665,780 = 20 · 483² makes P
   monotone; c u^J = (19/10)^(J−512)/2^J exactly. L498's constant satisfies
   (19319/10000)^65 < R = 65^65/(24^24 41^41) < (1932/1000)^65 and R < 2^65 as
   integer inequalities, so N_3(k)/2^k ≤ (483/500)^k. The telescoped ledger
   over (J, 2J] gives Σ_jumps g_(j−1)(0)/2^j ≥ c u^J − vhat^(2J) ≥ (c/2) u^J by
   P(J), the window holds at most J jump levels, so some jump j has
   g_(j−1)(0)/2^j ≥ (c/2) u^J / J. The share bound
   (2 den/num)^512 (num/den)^(j−1) / (2^j (c/2) u^J / J) equals
   (2 den/num)^512 (19/10)^512 J (10 num/(19 den))^J exactly at j − 1 = J and
   is strictly smaller for j − 1 > J, for each of 7/4, 28/15, 17/9, 243/128,
   each of which has num/den < 2 (needed for the step) and 10 num < 19 den (so
   the base is < 1). The proof's hypothesis j ≤ 2J is not used, as the reviewer
   says.
3. *The block family and all sixteen certificate cells, by a third route.*
   Distinct length-L windows of the driving word by a plain factor scan of the
   word to j ≤ 200,000: exactly 513 (m = 3, L = 512; ones-counts 323, 324) and
   257 (m = 5, L = 256; ones-counts 110, 111) — the Sturmian count L + 1, so the
   interval-block family is exactly the set of windows, as clause (ii)'s
   parenthetical says. Column sums by a backward covector pass written from the
   move table, cross-checked for E ≤ 8 by pushing every basis vector forward
   through the product. All sixteen recorded (lower, upper) rationals pass as
   single integer inequalities mincol · den^L > num^L, maxcol · den^L < num^L,
   and each is the extreme passing member of the frozen 17-entry ladder (which
   I verified is strictly descending). The certified set (upper < 19/10) is
   {2, 4, 5, 6} and the first lower reaching 19/10 is E0 = 12. For m = 5,
   E = 32: maxcol < 2^256 but maxcol · 256^256 ≥ 511^256, so the 2/1 upper is
   vacuous as stated. My mincol and maxcol agree digit for digit with the
   reviewer's `a2_colsums.json` at (m, E) = (3, 2), (3, 6), (3, 12), (3, 48),
   (5, 2), (5, 32).
4. *Clause (i) and (iv) at small horizons.* Brute-force enumeration of all
   parity words at k ≤ 13, E ≤ 6, both m: the ledger
   S_E(j) = 2 S_E(j−1) − Shed_E(j) − Esc_E(j) with the off-type term zero,
   monotonicity in k and in E, S_E(k) ≤ N_m(k) with equality iff
   E ≥ k − nu_m(k); the balanced ray has a_j = nu_m(j) at every level with
   S_0(k) = 1; exactly one residue class mod 2^k realizes its parity word in
   each rig (m, ±1) at k ∈ {6, 10, 13}; 3^12 > 2^19 and 5^7 > 2^16.

**Reviewer legs.** `a1_blocks.py` and `a5_crossing.py` rerun clean with their
recorded outputs; `a2_colsums.json` matches my values (above). The
`a5b_deep_ledger.out` and `a6_actual_word.out` outputs are consistent with the
report's figures (j* = 18411 at J = 18408 and J1, margins ~10^273–10^274,
brackets to j ≤ 6000 − L).

**Findings verified against the frozen bytes.** Finding 1: clause (ii) reads
"an exact superset" as of 2026-09-18T04:19:12Z (true — item 3 above) and
`main.py` has no leg comparing either (ii) conclusion with S_E(k); nothing in
the frozen bytes matches the "pre-freeze surface pass" the report says the
assignment described. Finding 2: clause (iii)'s "Nothing is asserted for E in
{7,...,11}" is literally contradicted by clause (ii)'s E = 7 and E = 8 cells;
the intended reading is "no anti-coverage"; not load-bearing. Finding 3:
`_proof.md`'s m = 5 paragraph asserts positive limiting survivor mass without
proof and no cited premise supplies it; it supports a non-claim only. Finding
4: R is undefined inside L115's statement field; the conclusion uses only the
two displayed properties. Findings 5–7 are informational and correct as
stated. None is a counterexample or an unsupported load-bearing step.

**Premise mapping (e) spot-checked against the premise statement fields as of
2026-09-18T04:19:12Z.** L47(iii) gives the class-to-word bijection for every k
and every odd b, L47(iv) the jump-level identity N(j+1) = 2N(j) − g_j(0);
L497(i) gives the L + 1 interval blocks as an exact superset of all windows for
(m, b) ∈ {(3, +1), (5, +1)} at any L, L497(iii) N3(k) ≥ (19/10)^(k−512) for all
k ≥ 1; L498(b) N3(k)^65 ≤ R^k for every k ≥ 1 and (c) R < 2^65 with the
isolating interval 19319/10000 < r3 < 1932/1000, equivalent to
R < (1932/1000)^65. The proof uses no more than these premises state; the
reviewer's table is accurate.

**Coverage.** No defect in the claim or in the review's coverage was found.
The verdict refutation-failed is warranted by what I checked.

## 4. Dependency standing — applicable reading

Live ledger at grading (the main checkout at its HEAD as of
2026-09-18T05:42:56Z, and the frozen `collatz/standing.md` as of
2026-09-18T04:19:12Z alike): L47, L497, L498 all read `proved`, tier 0, no
stale mark. Every one of the three is a load-bearing citation: L47(iii) for
the class-level clause of (i) and the realization clause of (iv); L497(i)
for every (ii) certificate; L497(iii) and L498(b),(c) for (iii). Under this
current reading part (e) fails and no tier is conferred.

Pending in this workflow, not filed: L47 graded PASS (tier-1 acceptance
unconditional); L48 PASS (tier 1 after L47); L498 PASS (tier 1 after L47);
L497 PASS (tier 1 after L47 and L498, and L48 if the integrator counts the
scope remark). If these are filed in that order and the ledger regenerated,
L47, L497 and L498 read tier 1 with no stale mark and part (e) passes.

Under the contract's pending-standing clause I identify the applicable reading
rather than granting a prospective tier: **at grading, the current reading
applies** — L115 stays at tier 0 with the PASS-graded record filed — and the
tier-1 acceptance takes effect only under condition 1.

## 5. Conditions

1. **Ordering (accepted-together rule).** Tier 1 for L115 takes effect only
   when L47, L497 and L498 each stand at tier ≥ 1 with no `standing: stale`
   mark in the live claim ledger at the moment L115's record is filed, each
   promoted before L115, with the ordering recorded on L115's card and on the
   three premise cards. Under the pending grades this means the chain
   L47 → L498 (and L48) → L497 → L115. If the condition is unmet at filing, no
   tier is asserted and L115 stays at tier 0 with this record retained; the
   acceptance becomes effective at the later filing that meets it, with no
   fresh review needed provided the L115 subject paths are byte-identical to
   their text of 2026-09-18T04:19:12Z.
2. **Independence fact on the record.** The filed record under
   `evidence/verify/refutation_review_3/` carries the reviewer's
   isolation-boundary disclosure and this grade's resolution (section 2)
   verbatim; the integrator must not strip either.
3. **Durable evidence.** The reviewer's legs (`indep.py`, `a1_blocks.py`,
   `a2_colsums_matrix.py`, `a3_dp_anchor.py`, `a4_semantic.py`,
   `a5_crossing.py`, `a5b_deep_ledger.py`, `a6_actual_word.py`, the eight
   `planted/` mutants with their outputs, and the recorded `.out` and `.json`
   files) are retained under the record with the report's rerun line; the
   scratch paths in the report's Subject block are rewritten to the retained
   repository-relative paths (mechanical path maintenance, visible in version
   control). The rerun instructions must state that `a2_colsums_matrix.py` and
   `a4_semantic.py` need numpy, which is not among the project's declared
   dependencies as of 2026-09-18T04:19:12Z (`pyproject.toml` lists
   `plasma-wiki` and `typer` only), and that `a5b_deep_ledger.py` runs about
   six minutes. My `grader_spot.py` may be retained beside them as the
   grader's spot-check.
4. **Extraction procedure.** Before any further blind review of any claim, the
   statement extraction must be cut at the end of the Conventions paragraph;
   `statement.md` here carried Area frame, How to verify, Standing, Roadmap and
   Research. A future reviewer who receives such a file is contaminated in the
   contract's sense unless a grader can make the materiality finding above,
   which should not be relied on.
5. **Scope of the acceptance.** The acceptance applies to the statement field,
   the Conventions paragraph, `_proof.md`, `evidence/_index.md`,
   `evidence/main.py` and `evidence/util/fragments.py` of L115 exactly as on
   2026-09-18T04:19:12Z. Findings 2 and 4 (wording) and Finding 3 (an
   unproved, non-load-bearing remark in the proof's m = 5 paragraph) do not
   affect the verdict; if the integrator lands their repairs, the card's
   standing line must say that the current text differs from the reviewed text
   and by exactly what, per the contract's rule that the owning page says
   whether the current text is the reviewed text. Finding 1's suggested
   evidence leg (both (ii) conclusions against S_E(k) at every certified cell)
   is worth landing but is not a condition of this grade.
6. **Verifier quotations.** The card sentence that records this cycle must
   quote the verdict word in full — refutation-failed — and name the reviewer
   and grader by role and model only.

## Subject facts for the record

- Reviewer: fresh-context session, Claude Fable 5.1 (per the report).
- Grader: separately spawned fresh-context session, Claude Fable 5.1.
- Subject date 2026-09-18T04:19:12Z; the L115 folder was
  byte-identical to it as of 2026-09-18T05:42:56Z.
- Evidence rerun by the grader: quick 20/20, full 37/37, exit 0, from
  an extraction of the tree as it stood on 2026-09-18T04:19:12Z.
- Grader's independent checks: `grader_spot.py` (exit 0), retained in this
  folder.
- Live ledger at grading: L47, L497, L498 at tier 0 (main HEAD as of
  2026-09-18T05:42:56Z); their PASS grades from this workflow are pending
  filing.
