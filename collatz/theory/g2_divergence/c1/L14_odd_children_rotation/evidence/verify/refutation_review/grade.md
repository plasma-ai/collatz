---
name: theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review/grade
title: 'Grade: L14 (odd children rotation) refutation-charge whole-claim review'
desc: |
  Grade of the L14 refutation-charge whole-claim review as of
  2026-09-18T14:25:53Z by a separately spawned fresh-context session
  (Claude Fable 5.1): contract and independence checks with the content
  test, the grader's own re-derivation of the two load-bearing steps,
  reruns of the author evidence, both reviewer legs and six planted
  controls, a spot-check program of its own, and a ruling on the D = 1
  coverage finding; grade PASS, tier 1 asserted with five filing
  conditions; tier 2 not asserted.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T21:05:00Z
---

# Grade: L14 (odd children rotation) refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Distinct from the author and from the reviewer; given only this assignment.

- **Report graded:** `report.md` in this folder
  (`collatz/theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review/`)
  with the reviewer's legs beside it (`independent_leg.py`,
  `crosscheck_author_shape.py`, `mutants/` with twelve variants and `.out`
  transcripts).
- **Subject:** the paths below as of 2026-09-18T14:25:53Z, read in a
  read-only checkout of the repository as it stood on that date (working
  tree clean before and after grading). Paths (wiki root
  `collatz/`): `theory/g2_divergence/c1/L14_odd_children_rotation/_index.md`
  (`statement:` field and the "Definition discipline (the u = 1 exception)"
  paragraph), `.../L14_odd_children_rotation/_proof.md`,
  `.../L14_odd_children_rotation/evidence/{_index.md,main.py}`; premise statement
  fields of `theory/g2_divergence/c1/L12_preimage_characterization/_index.md` and
  `theory/g2_divergence/c1/L13_ancestry_graph_structure/_index.md`; the L12 and L13
  rows of `collatz/standing.md`.
- **Law read first:** `wiki/verification.md` (Independence and the assignment;
  Report contract; Grading and claim standing; the full audit checklist and the
  Collatz-specific section) and `wiki/anatomy.md` section "Tiers", both as of
  2026-09-18T14:25:53Z.
- **Review type and verdict graded:** refutation-charge whole-claim review;
  reviewer's verdict **refutation-failed**.

## Grade: PASS

## 1. Contract check

Every required part is present and identifiable:

- Subject block: reviewer role and model, independence facts, frozen commit (short
  and full hash, commit time), extraction folder and the repository-relative paths
  it was taken from, exact claim scope and convention ("see (a); Map: C only"),
  reviewer code location and rerun instructions, author rerun line. Present.
- Independence section: separation from authorship, allowed vs actually read
  material, frozen subject unchanged (commit resolves, HEAD is the commit, tree
  clean, extraction untouched), excluded communication or search exposure. Present.
- (a) Restatement: all quantifiers, the u = 1 convention, the admissible-exponent
  parenthetical, the "uniformly in u and t" sentence, and the scope of (R)
  (sufficiency for all D; minimality not claimed; machine-witnessed D <= 6). I
  checked it clause by clause against the frozen `statement:` field; faithful.
- (b) Checklist verdicts: all seven canonical failure modes, all twelve named
  patterns, the Collatz-specific 2-adic conjugacy item, and the two neighboring
  disciplines each carry an explicit verdict or an explicit "not applicable".
  Nothing is silent.
- (c) Weakest steps: three re-derived (O-count bound in (R); "if" direction of
  the order argument in (3); oddness of every parameterized child in (1)).
- (d) Strongest attack: direct-inversion counterexample search on (R) with the
  reason it failed.
- (e) Dependencies: reading used (frozen `standing_rows.md` as of
  2026-09-18T14:25:53Z), L12 load-bearing at tier 1 with no stale mark, L13
  declared but not consumed, no batch-internal or tier-0 load-bearing citation.
- Numbered findings (four), dependency standing, verdict written in full,
  limitations, independence facts. Present.

The consumed-row list was derived from the frozen bytes, not taken from a
summary: the reviewer located the single L12 citation in `_proof.md` (R) and
checked that no statement or proof sentence consumes L13. I confirmed both by
reading the frozen proof: L12 is cited once, for the O-edge admissibility rule,
and L13 does not appear.

## 2. Independence check

- Read set: the extraction folder, `tools/` (harness, dyadic, package listings),
  `wiki/verification.md`, `wiki/anatomy.md` Tiers. All allowed. The report's
  content is explainable from that set alone; nothing in it could only have come
  from the card's Standing/Status/History/Roadmap text, research pages, other
  cards, `evidence/verify/`, or prior reviews or grades. The card path is
  inferred from sibling `name:` fields, as the report says, not from opening the
  card.
- Delegation: none. Messages: none received or sent.
- Frozen subject: I diffed every extraction file against the committed files
  of 2026-09-18T14:25:53Z for the proof, evidence index, `main.py`, the three
  `statement:` fields and the two standing rows. All byte-identical. The
  checkout held the repository as it stood on that date and its working tree
  is clean.
- Disclosed assignment content: the reviewer disclosed that the commissioning
  assignment listed attack surfaces, named the premises and stated the expected
  rerun outcome ("exit 0, 15 checks"). Ruling by the content test: none of this
  is excluded material. Attack surfaces are the refutation charge the contract
  requires (item 1); premise naming is contract item 2; the 15-check count and
  exit protocol are derivable from the frozen bytes (`main.py` has eleven
  `checker.check` sites, two of them inside functions called twice, 6+2+2+1+2+1+1
  = 15; the docstring and `evidence/_index.md` state exit 0 iff all pass). No
  attack direction in the report follows anything the frozen bytes do not
  themselves motivate, and the refutation charge was pressed harder than the
  assignment required (D = 1..9 witnesses, twelve mutants, forward-orbit route).
  Exposure immaterial; independence intact.

## 3. Mathematical check (not taken on trust)

Reruns, all from the frozen bytes with `PYTHONDONTWRITEBYTECODE=1`:

- Author evidence `main.py --quick` and `main.py`: 15 checks, `ALL CHECKS PASS`,
  exit 0 in each mode, Python 3.13.12, `tools` imported from the checkout of the
  repository as it stood on 2026-09-18T14:25:53Z. Legs and bounds match the
  docstring and `evidence/_index.md`.
- Reviewer's `independent_leg.py`: all legs A1-A7, B1-B4, C1, D1, E1-E5 pass,
  exit 0; E2's witness table matches the report exactly. `crosscheck_author_shape.py`:
  all four checks pass, exit 0.
- Six planted mutants (M1, M3, M5, M6, M10, M12) diffed against the frozen
  `main.py`: each is the one-token change the report describes, and each reruns
  to the recorded outcome (M1 three legs fail; M5 sufficiency fails then
  `TypeError` on a fractional modulus, nonzero exit; M6 only the witness leg
  fails; M10 the equidistribution leg fails; M3 and M12 pass, for the reasons
  the report gives, which I verified: x -> 10x + 1 is also a single 3^h-cycle,
  and no admissible k yields an even v).

The two most load-bearing steps, re-derived by hand:

1. **(3) valuation identity and single cycle.** 4 == 1 (mod 3) gives
   S_N = (4^N - 1)/3 == N (mod 3), so v_3(4^N - 1) = 1 when 3 does not divide N.
   For N = 3M, 4^N - 1 = (4^M - 1)(4^{2M} + 4^M + 1); the order of 4 mod 9 is 3
   (4, 7, 1), so 4^M mod 9 is 1, 4 or 7 and the quadratic factor is 3, 21 or 57
   mod 9, each == 3 (mod 9): exactly one factor of 3. Induction on v_3(N) gives
   v_3(4^N - 1) = 1 + v_3(N). Then sigma^N(x) = 4^N x + (4^N - 1)/3; from x = 0,
   sigma^N = id on Z/3^h forces 3^h | (4^N - 1)/3, i.e. v_3(N) >= h; conversely
   3^h | N gives 3^{h+1} | 4^N - 1, so (4^N - 1)x and 3(4^N - 1)/3 vanish mod 3^h
   for every x. The order of the permutation is 3^h; all cycle lengths are powers
   of 3 dividing 3^h, their lcm is their maximum, so a cycle of length 3^h exists
   and exhausts the 3^h-element set. Correct as written in the proof.
2. **(R) O-count bound.** An O-edge from x = 6j + 4 lands on 2j + 1, odd; an odd
   node is not == 4 (mod 6), so it has only the E-preimage: no admissible word
   contains OO, and a nonempty admissible word with even endpoint ends in E. For
   |w| <= D - 1 with even endpoint, the O's are pairwise non-adjacent among the
   first |w| - 1 positions, so b(w) <= ceil((|w| - 1)/2) <= ceil((D - 2)/2). For
   D = 2a this is a - 1 = J(2a) - 1; for D = 2a + 1 it is a = J(2a + 1) - 1; for
   D = 1, w is empty and b = 0 = J(1) - 1. Hence e(w) = J - b(w) >= 1 and clause
   (iii) at modulus 2*3^{e(w)} decides the mod-6 test identically over m and m'.
   An E-step doubles the difference and keeps 2*3^e | difference; an O-step
   divides it by 3 and drops one level; the base is m == m' (mod 2*3^J). Correct.

My own spot-check program (structurally distinct from both the author's and the
reviewer's; scratch only, not filed; exit 0, 4 s): the invariant (i)-(iii)
and the bound b(w) <= J - 1 checked
directly on 150 random pairs m == m' (mod 2*3^J) per D for D <= 9, with the tree
built by inverting C (a candidate is accepted only when C maps it back), the
bound attained for every D = 2..9; sufficiency of (R) over every class mod
2*3^{J(D)} with three random shifts below 2*3^J*10^8 for D <= 7; a full cycle
decomposition of x -> 4x + 1 on Z/3^h giving exactly one cycle for h <= 8; the
valuation identity by exact integers for N <= 20000 and at the targeted high
valuations N = c*3^j, j <= 14, c in {1, 2, 4, 5, 7, 8}; Q_M == 3 (mod 9) for
M < 3000; for every odd v <= 2*10^5 the forward parent oddpart(3v + 1) is a
non-3-multiple, k = v_2(3v + 1) has the parity clause (1) requires, and the
closed form returns v; v = u only at u = 1; and the D = 1 pair (2, 4) with shapes
{E} and {E, O}. All pass.

Dependency standing at grading: L12 is `proved`, tier 1, no stale mark in
`collatz/standing.md` as of 2026-09-18T14:25:53Z and in the main checkout's
live table as of 2026-09-18T19:46:23Z. L13 is declared but not consumed and
does not bear on (e).

## 4. Findings assessment

- Finding 1 (coverage word at D = 1): confirmed. The frozen `main.py` witness loop
  is `for depth in range(2, 7)`; the proof's caveat and `evidence/_index.md` say
  D = 2..6; the statement's "machine-witnessed for D <= 6" is over-inclusive at
  D = 1. The mathematical content at D = 1 is true and trivial (shapes of 2 and 4
  differ at modulus 2), and the reviewer's leg E2 witnesses D = 1..9. Not
  load-bearing: minimality is explicitly not claimed, and no clause of (0)-(4)
  or the sufficiency half of (R) depends on the sentence. This does not defeat
  the verdict; it is a precision defect to be reconciled at filing (condition 3).
- Findings 2-4 (L13 over-declared; "rooted tree" read as the word-set unfolding;
  the noisy mutant failure): confirmed as informational. For Finding 3, m = 4
  does recur at word OEE (4 -> 1 -> 2 -> 4 backward), and the proof and program
  define the shape as the set of typed path words, which is a tree for every m.

No finding is a mathematical error, a counterexample, or an unproved
load-bearing step. The verdict refutation-failed is warranted.

## 5. Tier assertion

Under `wiki/verification.md` (Independence and the assignment; Grading and claim
standing) and `wiki/anatomy.md` Tiers: this is a refutation-charge whole-claim
review whose verdict is refutation-failed and whose report meets the full
contract. **This PASS is the tier-1 acceptance of L14.** The card records tier 1
citing this grade and asserts none of its own; it names the reviewer and the
grader by role and model (reviewer: fresh-context session, Claude Fable 5.1;
grader: separately spawned fresh-context session, Claude Fable 5.1). No tier 2 is
asserted: L14 has no Lean declaration.

## Conditions

1. **Dependency at filing.** L12's live `collatz/standing.md` row must still read
   `proved`, tier 1, with no `stale` mark when the acceptance is filed (true as
   of 2026-09-18T14:25:53Z and as of 2026-09-18T19:46:23Z; the integrator
   re-confirms if the tip moves).
2. **Durable record.** File the report, the reviewer's legs (`independent_leg.py`,
   `crosscheck_author_shape.py`, the twelve mutants with their transcripts) and
   this grade under
   `collatz/theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/`,
   identifying the subject by date (2026-09-18T14:25:53Z) and
   repository-relative paths. Replace the machine-local scratch and checkout
   paths in the report's rerun lines and in `crosscheck_author_shape.py`'s
   import of the frozen `main.py` with repository-relative ones (mechanical path
   maintenance; the checks and subject stay unchanged). The filed record carries
   no launch commands, session or seat names.
3. **Finding 1 reconciliation.** The card's Standing paragraph records Finding 1.
   Either (a) leave the reviewed bytes as they are and rely on the filed
   reviewer leg, which witnesses minimality at D = 1..9, so that
   "machine-witnessed for D <= 6" is true of the card's retained evidence,
   stating that `main.py`'s own witness loop covers D = 2..6; or (b) repair the
   token (statement "2 <= D <= 6", or `range(1, 7)` in `main.py`) and have the
   standing line say the current text differs from the reviewed text at that
   token.
4. **Standing prose.** Reconcile the card's Standing and Roadmap in the same
   change: the sentences describing the earlier unrecorded review (which the card
   already says confers no tier) are replaced or subordinated by this filed
   acceptance, and the roadmap item "Tier 1 needs a retained record under
   `evidence/verify/`" is discharged. The card asserts no tier of its own beyond
   citing this grade.
5. **Ledger.** Regenerate `collatz/lemmas.md` and `collatz/standing.md` after the
   card's tier field changes; never hand-edit them.
