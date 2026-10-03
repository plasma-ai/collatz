---
name: theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/grade
title: 'Grade: L93 refutation-charge whole-claim review as of 2026-09-18T23:06:10Z'
desc: |
  Grade of the L93 refutation-charge whole-claim review as of
  2026-09-18T23:06:10Z by a separately spawned fresh-context session
  (Claude Fable 5.1): contract and independence checks with the content
  test, re-derivation of (V1), ENTRY and EXIT, reruns of the author
  evidence, the reviewer's legs and the five planted controls, and a
  brute-force check of its own; grade FAIL on the verdict category only,
  the explicitness side clause ruled refuted-as-stated; no tier asserted;
  seven conditions.
tags: []
sources: []
created: 2026-09-19T01:30:00Z
updated: 2026-09-19T01:30:00Z
---

# Grade: L93 refutation-charge whole-claim review as of 2026-09-18T23:06:10Z

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Distinct
from the author and from the reviewer; given only this assignment.

- **Report graded:**
  `report.md` beside this grade in
  `collatz/theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/`
  (reviewer: fresh-context session, Claude Fable 5.1; verdict as written:
  **refutation-failed**, with Finding 1 filed as a real minor defect and its
  reading deferred to the grader).
- **Subject:** the paths below as of 2026-09-18T23:06:10Z, read in a
  read-only checkout of the repository as it stood on that date, with a
  clean tree. Paths:
  `collatz/theory/spine_potential/L93_entry_sequence_realizer/_index.md`
  (`statement:` field, Conventions paragraph, the two Scope paragraphs),
  `.../_proof.md`, `.../evidence/_index.md`, `.../evidence/main.py`, the L26
  statement field and L26's row of `collatz/standing.md`.
- **Extraction fidelity (grader's check):** the extraction's statement text,
  Conventions paragraph and both Scope paragraphs are byte-identical to the
  card's front matter and body as of 2026-09-18T23:06:10Z; `_proof.md` and
  `evidence/main.py` in the extraction are byte-identical to the worktree
  files; the extraction's evidence index is the card's with the `verify/`
  sentence cut, which is the contract's cut. `depends_on: [L26]`, `tier: 0` at
  the revision.
- **Grader's own check:** brute-force route (no closed form, no lifting;
  exact `Fraction` arithmetic; `v2(0)` reported as `None`), at
  `grader_check.py` beside this grade in the record folder
  (exit 0, `GRADER CHECK: ALL ASSERTIONS PASS`); an author-evidence rerun from
  a scratch copy, not filed.

## Grade: FAIL (on the verdict category only; the report is not void)

The report meets the complete contract and its independence record holds.
Its mathematics is correct everywhere I checked. The grade is FAIL because the
whole-statement verdict **refutation-failed** is not warranted by the report's
own Finding 1, which I confirmed independently: under the frozen statement's
own hypotheses there are positive odd members `n_0` of the exact-`U` class for
which the statement's sentence "all data -- the class by its residue and
modulus, n_0, the block indexes and the depths -- explicit integers computed
exactly" is false, because the last-entry depth is `v2(0)`, not an integer.
An exact counterexample to a sentence of the frozen statement is a disproof of
that sentence, and the contract says a disproof of the frozen statement takes
the verdict word **refuted-as-stated**. The warranted verdict for this cycle is
therefore **refuted-as-stated on one side clause** (the explicitness clause's
"the depths ... explicit integers"), with Lemma V and every load-bearing
realizer clause surviving. That is the same standing the prior cycle as of
2026-09-18T14:25:53Z recorded for its side clauses, and the corpus's
frozen-statement rule (recorded on the card) does not let a grade both require
a repair and grant a tier to the repaired text.

## Tier: none asserted

The card stays at tier 0 (author-recorded). A PASS here would have been the
tier-1 acceptance; I decline it because the tree cannot warrant tier 1 for a
frozen statement one of whose sentences has a filed, rerunnable counterexample.
No Lean declaration exists for L93, so no tier-2 question arises and no
clean-checkout Lean gate condition applies.

## 1. Contract check

Every required part is present and identifiable in the report:

- Subject block (lines 6-64): reviewer role and independence facts; the frozen
  revision as short and full hash, confirmed by `git rev-parse HEAD`; the
  extraction's contents mapped to repository-relative paths; the law pages
  and the one `tools/` file read; what was not read; the claim scope and
  convention; the independent code's location and rerun lines; the verbatim
  author-evidence rerun with exit code, last line and timing.
- Attacks (eleven, each named with route and outcome).
- (a) Restatement preserving quantifiers, scope conditions and convention.
- (b) Checklist verdicts: an explicit verdict on all seven canonical failure
  modes, all twelve named patterns, the Collatz-specific 2-adic conjugacy
  item, and the two neighboring disciplines. I matched them item by item
  against `wiki/verification.md` as of 2026-09-18T23:06:10Z; none is silent.
- (c) Weakest steps: three re-derived ((V1) induction step; transfer of (V1)
  to the 2-adic point `x_W`; the (V3) exactness at interior entries and
  exits).
- (d) Strongest attack with exact witnesses and the reason it does not bring
  down the load-bearing clauses.
- Findings: eight, numbered, each with severity and load-bearing status.
- (e) Dependencies with the reading used (frozen `standing_rows.md`) and a
  request that the grader confirm the live ledger (discharged below).
- Verdict, spelled in full.
- Limitations (six).
- Independence section: separation from authorship, allowed versus actually
  read material, the frozen subject unchanged, no excluded communication or
  search exposure, no writes to the subject.
- Independent code with rerun instructions, structurally disjoint from the
  author's route (closed-form congruence versus letter-by-letter lifting;
  exhaustive residues and random large members of both signs versus
  enumeration below `2^{e+2}`).

## 2. Independence check

- The report discloses reading only the extraction folder in full,
  `wiki/verification.md` in full, `wiki/anatomy.md` lines 280-322 plus a grep
  of that file for "tier", `tools/core/dyadic.py` lines 1-40, a listing of
  `tools/` and a grep confined to `tools/`. All of this is inside the allowed
  set the report names. No delegation; no messages received or sent; no
  tree-wide search; no review, grade, research page or `evidence/verify/`
  folder opened.
- Content test: nothing in the report could only have come from excluded
  material. The card's Standing paragraph, its Roadmap and the retained prior
  record at `evidence/verify/refutation_review/` are never
  mentioned. The report's witnesses (Syr_{3,-1} with V = (1); Syr_{3,-3} with
  V = (2,1), d = (2,3)), its "genuine" probe (V = (2,1), d = (2,5)) and its
  non-expanding battery are all different from the prior cycle's examples
  (Syr_{3,-7}, x_W = 35; d = (1,2,5); V = (2,2), d = (5,9)). The overlap of
  informational Findings 4, 7 and 8 with prior-cycle roadmap items is what
  any careful reader of the subject alone would find.
- The quoted L37/L62 statement fields reached the reviewer as assignment
  text; the contract allows the assignment to carry claim statements, and the
  reviewer treated both as undeclared and consumed nowhere.
- The frozen subject stayed unchanged: the worktree held the repository as
  it stood on 2026-09-18T23:06:10Z; the L93 folder is unchanged between
  2026-09-18T23:06:10Z and the live main checkout's state of 2026-09-19
  (`git diff --stat` empty).
- The `tools/core/dyadic.py` fact the report relies on is as stated: `v2`
  raises `ValueError` on zero, "the valuation is infinite" (lines 15-27).

Independence is met.

## 3. Mathematical check

Re-derived by hand:

- **(V1) induction step.** On the exact-`u'` class the `(L-1)`-th odd iterate
  is `(a^{L-1} n + rho_{L-1})/2^{e'}`; the letter condition
  `v(n_{L-1}) = u_L` is `a^L n + rho_L = 2^{e(u)} (mod 2^{e(u)+1})`, one odd
  class for `n_{L-1}` mod `2^{u_L+1}` because `2^{u_L} - b` is odd; the map
  from the `2^{u_L}` subclasses of the class mod `2^{e'+u_L+1}` to the
  `2^{u_L}` odd classes mod `2^{u_L+1}` is well defined and injective
  (difference `t 2^{e'+1+s}` maps to `t a^{L-1} 2^{1+s}`, valuation
  `1+s <= u_L`), hence bijective. The reviewer's closed form
  `a^L n = 2^e - rho_L (mod 2^{e+1})` is equivalent: reducing it mod
  `2^{e_k+1}` and using `rho_L = a^{L-k} rho_k + b 2^{e_k} (odd)` recovers each
  earlier letter condition. Both routes are sound and agree.
- **ENTRY and EXIT.** From block `p_i` the orbit's word begins `V^{m_i}` and
  `x_W`'s word is `V` repeated; realization depends only on the residue mod
  `2^{(evens)+1}`, so `x_{p_i} = x_W (mod 2^{m_i sigma + 1})`, giving the bound.
  Interior entries: the next letters are `c = v_1 + 1` and `v_1`, so (V3) gives
  exactly `m_i sigma + v_1`. Exits at `q_i`: empty shared prefix, letters
  `v_1 + 1` versus `v_1`, so exactly `v_1`. (V3) itself: with `A < B`,
  `a n_j(y) + b = 2^A` and `a n_j(x) + b = 0 (mod 2^{A+1})`, so the
  difference has valuation exactly `A`; all steps hold for odd 2-adic `x`.

Reruns and my brute-force route (all deterministic):

- Author's evidence from a scratch copy, Python 3.13.12:
  `PYTHONDONTWRITEBYTECODE=1 python3 main.py --quick` exit 0, last line
  `L93 evidence: ALL CHECKS PASS`, 0.03 s user / 0.16 s wall; full mode exit 0,
  same last line, 0.05 s user / 0.17 s wall. Matches the report.
- Reviewer's `leg.py`: exit 0, `L93 reviewer leg: ALL ASSERTIONS PASS`,
  5.88 s wall; 856 (word, map) pairs, 480 transport pairs, 5280 realizer runs
  (1840 non-expanding, 1440 with `a < 0`), 41 `v2(0)` last-entry runs.
  `witness.py`: 20 of the 41 under the statement's hypotheses (expanding `V`,
  positive `n_0`); `witness2.py`: the N = 2 witness reproduces and the small
  search for N >= 2 witnesses with `a + b > 0` finds none. Both exit 0.
- Planted controls: each is a one-line change of the author's `main.py`
  (I diffed all five). `mut1` (sign in `depth`), `mut2` (class reduction
  modulus), `mut3` (periodic-point numerator), `mut4` ((V1) enumeration
  modulus) exit 1; `mut5` (connector `v_1 + 2`, a true variant) exit 0. As
  reported.
- Grader's brute-force route: (V1) holds on 312 (map, word) pairs over eight
  maps including `a < 0`, `|a| = 1` and `a + b = 0` (exactly one odd residue
  mod `2^{e+1}` realizes each word); the author's demo reproduces from the
  hand-derived congruence with membership confirmed by simulation (entries
  `[13, 22, 43]`, exits `[1, 1]`); interior exactness and exit exactness hold
  on other class members and on `(-3, 1)` and `(5, -3)`.
- **Finding 1 witnesses confirmed.** Syr_{3,-1}, V = (1): `3 > 2`, `x_W = 1`,
  `Syr(1) = 1`; d = (3,) gives U = (1,1,1), whose exact class mod 16 is `{1}`
  (realizers below 32 are exactly 1 and 17); the least positive member
  `n_0 = 1` equals `x_W`, so `x_{p_1} - x_W = 0`; `a + b = 2 > 0`, so the map
  is inside the positivity regime. Syr_{3,-3}, V = (2,1): `9 > 8`, `x_W = 21`
  (cycle 21 -> 15 -> 21, valuations 2, 1); d = (2,3) gives m = (1,1),
  U = (2,1,3,2,1), class 53 mod 1024; orbit 53, 39, 57, 21, 15 with
  valuations 2, 1, 3, 2, 1; interior entry depth 5 = `m_1 sigma + v_1`, exit
  depth 2 = `v_1`, last entry `x_{p_2} = 21 = x_W`, depth `v2(0)`. So the
  degeneracy is not confined to N = 1, which refines the prior grader's
  observation that the connector excludes it beyond N = 1 (the connector
  excludes `x_W` as `n_0`, not as `x_{p_N}`); no exit clause is affected.

Ruling on the two sentences Finding 1 names:

- The statement field's "the depths -- explicit integers computed exactly":
  **disproved** in the exhibited instances. The clause lists the depths among
  the data; in those instances one depth is `v2(0)`, which the corpus itself
  treats as infinite and not an integer.
- The Conventions' "the entry depth ... is well-defined and sign-blind":
  **not disproved**. It defines the depth as a 2-adic valuation and claims
  well-definedness, not finiteness; `v2(0) = +infinity` is the standard value,
  as the prior grader also read it. It should still be made explicit at
  repair.

Dependency standing (grader's live check): L26 reads `proved`, tier 1, Lean
`Collatz.L26.claim`, no stale mark, both in the frozen row as of
2026-09-18T23:06:10Z and in the live ledger of the main checkout of the
repository as it stood on 2026-09-19. The proof cites L26 only
for the affine window form, which it derives inline for general odd `(a, b)`;
either reading of (e) passes. L37 (tier 0) and L62 (tier 0) are cited as
terminology and context and consumed by no step; not (e) citations. Part (e)
is satisfied.

Verifier-quotation check (grader's, not blind): the card's Standing paragraph
describes the prior cycle as verdict refuted-as-stated on two side clauses,
grade PASS, no tier asserted; the retained record at
`evidence/verify/refutation_review/` says the same.

## 4. Why FAIL and not PASS or WITHHELD

- Not PASS: PASS on a refutation-failed verdict is the tier-1 acceptance, and
  the frozen statement contains a sentence with a confirmed counterexample
  under its own hypotheses. Tier honesty forbids asserting a tier the tree
  cannot warrant, and the prior cycle on this same card treated a side clause
  marked "not load-bearing" exactly this way. The reviewer expressly left this
  reading to the grader, and the witnesses in (d) are the disproof.
- Not WITHHELD: no contract or independence fact is unmet, and something in
  the claim is false.
- The FAIL is confined to the verdict category. The review's coverage is
  thorough, its attacks are serious and structurally disjoint from the
  author's route, its findings are exact and rerunnable, and it found the
  defect itself. The report is the record of this cycle and should be
  retained.

## 5. Conditions

1. Retain this cycle's record under
   `collatz/theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/`
   (for example `refutation_review_2/`): `report.md`, `leg.py`,
   `witness.py`, `witness2.py`, the five planted controls (as the one-line
   diffs against `evidence/main.py`, or as copies) with their `.out` files,
   this grade, and the grader's `grader_check.py` with its output. The filed
   copies replace the machine-local scratch paths with repository-relative
   paths (mechanical path maintenance); no person, seat, session or harness
   names appear in them. The retained scripts must exit 0 when rerun.
2. The filing page and the card's Standing paragraph carry, spelled in full:
   the reviewer's verdict as written (**refutation-failed**, Finding 1 filed,
   reading deferred to the grader) and this grade's ruling (**FAIL** on the
   verdict category; the explicitness side clause is **refuted-as-stated** by
   the witnesses Syr_{3,-1}, V = (1), d = (3,), n_0 = 1 and Syr_{3,-3},
   V = (2,1), d = (2,3), n_0 = 53; Lemma V, the class structure, every entry
   bound, interior exactness, exit exactness, the ordering, positivity for
   `a > 0, a + b > 0` and the dual-contract sentences survive; no tier). The
   review's closed-form class and its 5280-run all-members battery are on the
   record as an independent confirmation of the surviving clauses.
3. Repair as a new revision of the card and proof page, not an edit of the
   reviewed bytes, disclosed in Standing: restrict the statement's
   explicitness clause to the certified values (`m_i sigma + v_1` at interior
   entries, `v_1` at exits, the bound `m_N sigma + 1` at the last entry) as
   explicit integers, and state that the measured last-entry depth is finite
   unless `x_{p_N} = x_W`, in which case the orbit has landed on the periodic
   point and follows W forever; make the same change to the proof page's
   EXPLICITNESS clause; state the convention `v2(0) = +infinity` in the
   Conventions paragraph; guard the evidence's `v2` against a zero argument so
   it raises instead of looping (the existing Roadmap item). Status stays
   `proved` for the mathematics once the repair lands; tier stays 0.
4. No tier is asserted. Tier 1 requires a fresh blind refutation-charge review
   of the repaired frozen bytes under the full contract and a separate grade;
   this grade does not pre-accept that outcome, although the record supports
   it.
5. Consumers: L112 consumes Lemma V (V1)-(V3) and the grounding fact that
   `x_W` is an odd 2-adic unit with word `V` repeated, both surviving; L329 and
   L335 cite Lemma V's nonemptiness and the dual contract as context. No
   consumer reads the explicitness clause; no stale mark is warranted. The
   integrator confirms this from statement and proof sites as well as
   `depends_on`.
6. Dependency reading at filing: L26 `proved`, tier 1, no stale mark as of
   2026-09-18T23:06:10Z and as of 2026-09-19; consumed for a fact the proof
   derives inline, so `depends_on: [L26]` may stay as attribution or be
   dropped under the open Roadmap item without affecting (e).
7. The reviewer's informational Findings 2-8 (L26 attribution only; L37/L62
   undeclared and unconsumed; "expanding" idle for the depth clauses; the gap
   paragraph silent on a first letter below `v_1`; depth range not pinned to
   non-negative integers; evidence coverage limited to `(3,1)`, the least
   member and `a > 0`; the dual-contract glosses without a precise negation)
   stand on the record and fold into the card's existing Roadmap item; none
   affects standing.
