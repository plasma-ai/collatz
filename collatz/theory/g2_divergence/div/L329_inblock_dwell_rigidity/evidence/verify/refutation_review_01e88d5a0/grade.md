---
name: theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/grade
title: Grade of the L329 refutation-charge whole-claim review
desc: |
  Grade of the L329 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence
  checks (extraction verified against the frozen bytes; no exposure),
  reruns of the author evidence, the reviewer's legs and the planted
  copies, the grader's own third-route spot-check and re-derivation of
  clauses (a) to (f) with the (f) witness and corrected argument; grade
  PASS, tier 1 for L329 as frozen at 01e88d5a0, with filing conditions.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# Grade of the L329 refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Distinct
from the author and from the reviewer; given only this grading assignment;
received no messages; delegated nothing.

- Report graded: `report.md` in this folder (with the reviewer's independent
  legs at `legs.py` and planted controls at `planted/p1.py`..`p6.py` beside
  it).
- Subject: L329 (in-block dwell rigidity) frozen at revision `01e88d5a0`
  (`01e88d5a0095d98557da460abc3b43cf79eda510`), read from a read-only
  worktree, which resolved to that commit with a clean status before and
  after every rerun. Paths:
  `collatz/theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index.md`
  (statement field), `.../_proof.md`, `.../evidence/_index.md`,
  `.../evidence/main.py`; premise statement field of
  `collatz/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md`;
  standing rows of L325 and L329 in `collatz/standing.md`; `tools/` at the
  same revision.
- Law read: `wiki/verification.md` (whole page) and `wiki/anatomy.md`
  `## Tiers`, both at `01e88d5a0`.

## Grade: PASS

Verdict accepted: **refutation-failed** for the frozen statement field of
L329, clauses (a) to (f) and the GUARD sentence, under its own stated
convention. Tier asserted: **1**, under the conditions in the last section.

## 1. Contract check

Every required part is present and identifiable.

- Subject block: reviewer role and model, independence facts, frozen commit,
  repository-relative paths of statement, proof, evidence, premise and standing
  rows, the `tools` files read, exact claim scope and convention, reviewer code
  location and rerun line, author rerun line. Present.
- Attacks: twelve numbered attacks, each with its method and outcome. Present.
- Numbered findings: six, each with severity and load-bearing status. Present.
- (a) Restatement: all six clauses and the guard restated with quantifiers and
  convention. Present and faithful (checked against the statement field).
- (b) Checklist verdicts: every canonical failure mode, every named pattern,
  the Collatz-specific 2-adic item, and the two neighboring disciplines each
  carry an explicit verdict or an explicit "inapplicable". Present.
- (c) Weakest steps: three re-derived. Present.
- (d) Strongest attack: the (f) induction attack, with its exact witness.
  Present.
- (e) Dependencies: L325 classified from the frozen bytes, with the current
  and prospective readings; L320 recorded as not consumed. Present.
- Verdict: written in full as refutation-failed. Present.
- Limitations: present.
- Independence section: present, covering separation from authorship, allowed
  and actually read material, subject unchanged, no excluded exposure.

I verified the extraction the reviewer read against the frozen bytes:
`_proof.md` and `evidence/main.py` are byte-identical to
`git show 01e88d5a0:<path>`; `evidence/_index.md` differs only by the omitted
`evidence/verify/` link paragraph the preparer note declares; the L329
statement field and the L325 statement field in the extraction equal the
front-matter fields of the frozen cards; the standing rows equal the frozen
`collatz/standing.md` rows. The extraction is the subject the contract
prescribes (statement, proof, evidence without `verify/`, premise statement,
premise standing rows) and nothing else.

## 2. Independence check

Judged from the report's disclosures and by the content test.

- The reviewer names its read set (the extraction folder, four `tools` files,
  the two law pages) and states it read no card, research page, `verify/`
  folder, review or grade, received no messages and delegated nothing.
- Content test: nothing in the report could only have come from excluded
  material. The card body at `01e88d5a0` (outside the subject) describes an
  earlier unreported review with a Lemma T inverse at N = 25 and a 300-letter
  (f) run at j = 12 and j = 20, and names L343, L335, L330 and L93 as context.
  The report mentions none of those claims, none of those parameters (it runs
  Lemma T to N = 14 over all vectors and the (f) mechanism at j = 2..12), and
  its central finding, the b_j versus c_j defect in (f), is absent from the
  earlier description and would not follow from it (the earlier run at j = 12
  and 20 sits exactly where the literal induction happens to survive under a
  low-side rule). The direction of attack was not steered by excluded text.
- The report's remark that L325 has a "pending grade" is an assignment fact
  (L325 is in the same review batch, and the contract's item 6 asks for both
  readings when a dependency's grade is pending). It carries
  no mathematical content and L325 is not load-bearing here, so it is
  immaterial under the content test.
- The reviewer's route is structurally distinct from the author's: pair-state
  DP for W against the author's three-state machine; Lemma T by inverse
  reconstruction against forward enumeration; runs cut by explicit T-steps
  against `syr_step`; block-exhaustive pinning over every odd x in B_j and
  every odd seed below 2^13 against four reference orbits. Rerunning the
  author's code was done in addition, not instead.
- The frozen subject stayed unchanged: the worktree resolves to
  `01e88d5a0095d98557da460abc3b43cf79eda510`, clean.

No independence fact is unmet.

## 3. Mathematical check

I did not take the verdict on trust.

**Author evidence rerun** (from the frozen worktree, `python3` 3.13.12,
`PYTHONPATH` set to the worktree): `main.py --quick` exit 0, 21 checks pass;
`main.py` exit 0, 22 checks pass, 0.16 s. Matches the report and the
evidence index.

**Reviewer legs rerun**: `python3 legs.py` exit 0, all legs pass, 2.5 s;
printed values (max in-block dwell 8, 8, 9, 10, 11 for j = 12..16; L*(12..16)
= 10, 11, 11, 12, 13; the j = 2 witness) match the report. The six planted
copies differ from the frozen `main.py` by exactly the one line the report
describes for each, and each `.out` shows the FAIL lines the report lists.

**Grader's own spot-check** (third route, `grader_spot.py` here, standard
library, exact integers and Fractions, exit 0): W by a 3-state transfer
vector against brute force to m = 14, recurrence and 3^m W(m) <= 2 4^m to
m = 1500; the E bracket attained at both ends for m <= 12; the complement
identity to j = 2000; Lemma T as 2^N distinct vectors for N <= 16 and the
algebraic injectivity step (same parity and T(x) == T(x') mod 2^N forces
x == x' mod 2^{N+1}) for N <= 11; the run-count law on 450 seeds of a
different family (2^k+1, 2^k-1, 400 random 40..64-bit odd seeds) and
cross-orbit pinning on 656 multi-entry (j, prefix) classes; the delta
certificates as squared exact rationals; the (d) geometric form for all
L < L*(j), j < 300; 2^79 < 3^50 and the L*(j) chain to j = 2000; and the (f)
witness and repair below.

**Re-derivation of the two most load-bearing steps.**

1. Clause (c). Lemma T: P_{N+1}(x) = (x mod 2, P_N(T(x))) is well defined
   because x == x' mod 2^{N+1} gives equal parity and T(x) - T(x') in
   {3(x-x')/2, (x-x')/2}, a multiple of 2^N; injective because equal vectors
   give equal parity and T(x) == T(x') mod 2^N, whence x == x' mod 2^{N+1} in
   both parity cases; bijective by counting. A run with dwell >= L has a
   length-(L-1) prefix w in a factor-closed language of W(L-1) words; w fixes
   the first E(w) = (L-1) + b(w) parities as blocks 1 0^{v-1}; no-11 gives
   b(w) >= floor((L-1)/2) so E(w) >= E_min(L); entries sharing w are congruent
   mod 2^{E(w)}; a class mod 2^E meets 2^j consecutive integers in exactly
   2^{j-E} points when E <= j and at most one otherwise, both at most
   max(1, 2^{j+1-E}); entries are distinct by the pairwise-distinct hypothesis.
   Hence R_j(L) <= W(L-1) max(1, 2^{j+1-E_min(L)}). Sound. The reviewer's
   Finding 2 (the written injectivity paragraph handles only lifts of one class
   mod 2^N) is accurate and low-severity: the other case is the induction
   hypothesis applied to the prefix.
2. Clause (f) and Finding 1. For real x, (3x+1)/4 >= 2^j iff x >= c_j :=
   (2^{j+2}-1)/3 and (3x+1)/2 < 2^{j+1} iff x < c_j. Since c_j - b_j = 1 (even
   j) or 1/3 (odd j), the written induction's high-region map sends every
   nondegenerate real interval inside (b_j, c_j) below 2^j; at j = 2, b_2 = 4,
   c_2 = 5, the low region (4, 4] is empty and (4, 5) maps to (13/4, 4). I
   also found that under a high-side-preferred choice the literal b_j
   induction leaves the block at the first letter for every j = 2..9, since
   (b_j, 2^{j+1}) maps to an interval starting below 2^j. So the inductive
   step as written is false: the "real-interval content of (a)" it invokes has
   threshold c_j, not b_j. This is a genuine defect in the frozen proof and
   the reviewer's classification is right: it is not a disproof of (f). The
   corrected argument is complete: f_1 maps [2^j, c_j) onto
   [(3 2^j+1)/2, 2^{j+1}) and f_2 maps [c_j, 2^{j+1}) onto
   [2^j, 3 2^{j-1} + 1/4), both inside [2^j, 2^{j+1}) for j >= 1 (endpoint
   algebra checked exactly to j = 300); any nondegenerate open interval in the
   open block has a nondegenerate open piece on one side of the single point
   c_j, whose image under the matching increasing affine map is a nondegenerate
   open interval inside the open block; induction gives a word of every length
   with a nonempty real realizer set. I ran that induction under the opposite
   choice rule from the reviewer's to 200 letters for j = 2..10 and realized
   each word exactly from a midpoint of the pulled-back start interval; the
   words avoid 11 and 222. Statement (f) is true; the record now holds a
   complete proof of it (report Finding 1 and part (c) item 1, Legs E1-E5,
   and this re-derivation).

I also re-derived (a) at both parities, the (b) compositions (9x+7)/16 and
(27x+37)/64 with the j >= 1 threshold, the (d) algebra to q = sqrt2/3 with the
Abel summation and q/(1-q) < 1 iff q^2 < 1/4, and the (e) chain
L*(j)-1 <= (2/3)(j+1)+2, (32/9)(4/3)^{(2/3)(j+1)} < 6 2^{(7/25)(j+1)} via
(4/3)^{50} < 2^{21} iff 2^79 < 3^50. All hold. The (e) sentence
"rarity 2^{-(18/25) j} against block capacity" and the (f) parenthetical
"coding of rotation by log2(3) - 1" are structural descriptions (the proof
says "o(1) corrections"); neither carries a constant and neither is refuted.
Findings 3 to 6 are accurate and none is load-bearing.

**Ruling on the verdict word.** The law reserves "proof defective; statement
unresolved" for a proof failure with no other complete proof. Here the frozen
argument for (a) to (e) survived every attack, and for (f) the report exhibits
the exact defect, its witness, and a complete corrected argument that changes
one constant, verified exactly by the reviewer and re-derived independently by
this grader. The statement is therefore resolved, not unresolved, and no
clause was refuted. refutation-failed is warranted for the frozen statement,
with the proof-text defect recorded as a finding and repaired at filing
(condition 1).

## 4. Dependencies

Read at `01e88d5a0`, which is also the live main checkout at grading: L325
proved, tier 0, Lean declaration `Collatz.L325.claim`; L329 proved, tier 0.

L325 is not load-bearing. The only orbit property any step of (a) to (f) uses
is "all orbit values are pairwise distinct", which is a hypothesis written
into L329's own statement (in the definition of a j-run and again in (c));
T, the Syracuse step, the blocks, runs, dwell and internal words are
elementary definitions that need no L325 assertion. L325(a) only says which
orbits meet the hypothesis; L325(b), (c), (e) are unused. So part (e) passes
under the current reading (L325 at tier 0) and identically under any later
standing of L325; this grade is not conditional on L325's tier. L320 is named
only as not consumed. Lemma T is proved on the page. No consumed row was
omitted from the assignment.

## 5. Tier assertion and conditions

Under `wiki/verification.md` (Independence and the assignment; Grading and
claim standing) and `wiki/anatomy.md` Tiers, a PASS grade on a
refutation-charge whole-claim review whose verdict is refutation-failed is the
tier-1 acceptance. This grade asserts **tier 1** for L329 as frozen at
`01e88d5a0`, subject to these conditions at filing:

1. **Repair the (f) proof text and disclose it.** In `_proof.md` section (f),
   replace the split at b_j by the real threshold c_j = (2^{j+2}-1)/3 (with
   the note c_j = b_j + 1 for even j and b_j + 1/3 for odd j), and replace the
   appeal to "the real-interval content of (a)" by the explicit real
   inequalities: f_1 maps [2^j, c_j) into [(3 2^j+1)/2, 2^{j+1}) and f_2 maps
   [c_j, 2^{j+1}) into [2^j, 3 2^{j-1} + 1/4). The card's Standing paragraph
   states that the current (f) proof text differs from the reviewed text at
   `01e88d5a0` by exactly this correction, which the report specified and
   verified (Finding 1, Legs E1-E5) and this grade re-derived. If the text is
   left as reviewed instead, the Standing paragraph must say that the (f)
   inductive step as written is false on (b_j, c_j) and cite the report's
   corrected argument. The first option is recommended; either satisfies this
   grade.
2. **File the record and reconcile standing in the same change.** Retain the
   report, this grade, and the reviewer's `legs.py` (standard library only;
   rerun `python3 legs.py`, exit 0 iff all legs pass) under the card's
   `evidence/verify/` as the independent leg of this review, keeping the
   earlier retained harness there labeled as a leg without a report. The
   card's Standing paragraph cites the frozen subject `01e88d5a0`, the report
   and grade by their filed paths, and identifies reviewer and grader by role
   and model only; the description of the earlier unreported review is
   replaced by this filed record; the tier-1 roadmap item is closed; the
   ledger and standing views are regenerated. The card records the tier citing
   this grade and asserts none of its own.
3. **No conditions on L325.** The `depends_on: [L325]` entry may stay as
   ambient context or be dropped (report Finding 4); it does not affect this
   grade.
4. **Recommended, not required.** Add the omitted sentence to Lemma T's
   injectivity paragraph (Finding 2); qualify the rotation-coding parenthetical
   as holding up to o(1) corrections (Finding 3); the evidence leg
   "q/(1-q) < 1 via 8 < 9" has a literal first conjunct (Finding 5); the
   "exceptional prefix" wording (Finding 6).
5. No person, seat, session or harness name appears in the filed record.
