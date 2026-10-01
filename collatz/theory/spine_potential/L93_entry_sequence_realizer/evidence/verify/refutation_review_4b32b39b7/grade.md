---
name: theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_4b32b39b7/grade
title: Grade of the L93 whole-claim refutation review
desc: |
  Grade of the L93 refutation-charge whole-claim review at subject
  revision 4b32b39b7 by a separately spawned fresh-context session
  (Claude Fable 5.1): contract and independence checks with the content
  test, reruns of the author evidence and the reviewer's code, the
  grader's own re-derivation of (V1), the entry and exit clauses and both
  refuting witnesses; grade PASS on a verdict of refuted-as-stated, no
  tier asserted, five filing conditions.
tags: []
sources: []
created: 2026-09-18T21:00:00Z
updated: 2026-09-18T21:00:00Z
---

# Grade of the L93 whole-claim refutation review

***

- **Grader:** separately spawned fresh-context session, Claude Fable 5.1.
  Distinct from the author and from the reviewer; given only this assignment.
- **Report graded:** `report.md` in this record folder (reviewer:
  fresh-context session, Claude Fable 5.1; verdict **refuted-as-stated**,
  confined to two side clauses).
- **Subject:** revision `4b32b39b7`
  (`4b32b39b725ee42af9a3d2dfdacdfcc00bab1495`), confirmed as HEAD of the
  read-only worktree; `git diff 4b32b39b7 HEAD` on the subject paths is empty.
  Paths: `collatz/theory/spine_potential/L93_entry_sequence_realizer/_index.md`
  (statement field, Conventions, "The infinite boundary", "Scope honesty"),
  `.../L93_entry_sequence_realizer/_proof.md`,
  `.../L93_entry_sequence_realizer/evidence/_index.md`,
  `.../L93_entry_sequence_realizer/evidence/main.py`; premise statement fields
  `collatz/theory/spine_potential/L26_schema_v1_reduction/_index.md` and
  `collatz/theory/spine_potential/L37_vt_transition_structure/_index.md`;
  standing rows for L26 and L37 in `collatz/standing.md`.
- **Law read:** `wiki/verification.md` (whole), `wiki/anatomy.md` "Tiers".
- **Grader code:** `grader_check.py` in this record folder (standard
  library only; `PYTHONDONTWRITEBYTECODE=1 python3 grader_check.py`).

## Grade: PASS

The report meets the contract, its independence record holds, and its verdict
is warranted by what I checked. The frozen statement contains a false clause
with an exact witness, so **refuted-as-stated** is the correct verdict word;
the load-bearing mathematics (Lemma V and every depth clause of the realizer)
survived the reviewer's attacks and mine.

## Tier: none asserted

The verdict is refuted-as-stated, so this grade is not a tier-1 acceptance.
The claim keeps tier 0 (author-recorded). A repaired statement is a new frozen
subject and needs its own review; this grade does not pre-accept the
reviewer's closing sentence that a repaired statement "would be
refutation-failed", although the record supports it.

## 1. Contract check

Every required part is present and identifiable:

- Subject block: reviewer role and independence facts, frozen revision
  (confirmed as HEAD), repository-relative paths, the extraction and its
  cut, read set and not-read list, code location with rerun instructions,
  author-evidence rerun lines. Present.
- (a) Restatement: quantifiers, scope ("any odd a, b", no sign
  restriction), convention (depth `v2(n den - num)`), and the dual contract
  preserved. Present.
- Attacks: ten enumerated attacks, each with outcome. Present.
- Findings: eight numbered, each with severity, load-bearing status and
  exact witness where refuting. Present.
- (b) Checklist: an explicit verdict on every canonical failure mode, every
  named pattern, and the Collatz-specific 2-adic conjugacy item;
  inapplicable modes marked; "Verifier quotations" correctly left to the
  grader. Present.
- (c) Weakest steps: three, re-derived. (d) Strongest attack: stated for
  the core and for the statement. (e) Dependencies: L26 (declared), L37
  (undeclared, proof-cited), L62 (context) each classified with the frozen
  standing rows and a request that the grader confirm the live ledger.
  Present.
- Verdict, spelled in full, with the refuted and surviving parts listed.
  Limitations. Independence section. Present.

## 2. Independence check

- The report discloses its read set: the extraction folder, `tools/`, and
  the two law pages. `grep -rn L93 tools/` returns nothing, so `tools/`
  carried no subject material. No `evidence/verify/` folder exists under
  L93 at `4b32b39b7`, so no prior record could have been read there.
- The extraction's `_proof.md`, `evidence/main.py` and `evidence/_index.md`
  are byte-identical to the subject files (`diff` empty); `statement.md`
  matches the card's statement field, Conventions, infinite-boundary and
  Scope paragraphs; `standing_rows.md` matches `collatz/standing.md`.
- Content test: nothing in the report could only have come from excluded
  material. The card's Standing paragraph describes an earlier unretained
  review (word battery, `V = (1,1,2)` at depths `(3,5,8,13)`, a
  blindness control); the report never mentions it and uses different
  words, depths and maps. The report's Finding 1 contradicts the Standing
  paragraph's sentence that the sign parenthetical is "scoped exactly",
  which the reviewer could not have seen.
- No delegation, no messages, no tree search declared; the code lives in
  the review's `work/` folder; the worktree is unmodified.

## 3. Mathematical check (not taken on trust)

Author evidence rerun from a scratch copy of the frozen `main.py`:
`--quick` exit 0 (5 legs, 0.04 s user) and full exit 0 (0.05 s user), as the
report and docstring state.

Reviewer code rerun: `probes2.py` exit 0 and `plants.py` exit 0 reproduce
every line the report cites (six plants caught in both modes; P7 not
caught, as the report explains). `attacks.py` prints legs A-D exactly as
reported (1536 closed-form-versus-brute-force pairs, 1800 random transport
pairs, 1440 periodic points with 155 sign-remark failures all on `a < 0`,
the 13-case all-member replay) and then **exits 1 at leg E** with the
reviewer's own `AssertionError: no integer preimage?` -- deterministic (the
function has no randomness; `2^8 - rho_6 = 4781` is not divisible by
`3^6`). No finding relies on leg E; Finding 2's witnesses come from
`probes2.py`. This is a defect in the retained reviewer code, not in the
review's coverage; see condition 1.

Re-derivation of the two most load-bearing steps and the refuting
witnesses, by my own code (integer arithmetic; periodic points as
`fractions.Fraction`; classes found by letter-by-letter lifting, a route
different from the reviewer's closed form):

1. **(V1)** on `(3,1)`, `(-3,1)` and `(3,-7)`: for all 120 words of length
   `<= 4` over `{1,2,3}`, the odd integers in a symmetric window realizing
   the word exactly form exactly one nonempty class mod `2^{e(u)+1}`.
   I also checked the reviewer's closed-form argument by hand: from
   `a^L n + rho_L = 2^e (mod 2^{e+1})` and `u_L >= 1`, the prefix quantity
   `X = a^{L-1} n + rho_{L-1}` satisfies `aX = -b 2^{e'} (mod 2^{e'+1})`,
   hence `X = 2^{e'} (mod 2^{e'+1})` because `-a^{-1} b` is odd; descent
   gives every prefix condition. Sound for any odd `a, b`.
2. **ENTRY/EXIT** replayed on every member in a window of nine consecutive
   members (both signs) for the author's demo `(3,1)`, `V=(1,2)`,
   `d=(10,20,40)` (entries `[13,22,43]`, exits `[1,1]`, matching the
   author's expected lists), and for `(3,1)`, `V=(1,1,2)`, `d=(3,5,8,13)`;
   `(3,-7)`, `V=(1,2)`, `d=(1,)`; `(-3,1)`, `V=(1,2)`, `d=(4,9)`; `(5,1)`,
   `V=(2,)`, `d=(4,9,11)`. Every `>= m_i sigma + 1 > d_i`, interior
   exactness `m_i sigma + v_1`, and exit `= v_1` clause held on every
   member; one depth profile per class. This matches the reviewer's leg D.
3. **Finding 1 witness** (statement field, "negative exactly when b > 0"):
   `(a,b) = (-3,1)`, `V = (1,2)`, expanding (`9 > 8`). Solving the
   two-block fixed-point equation directly, `x_W = b(a+2)/(8 - a^2) = +1`,
   an odd unit whose exact v-word is `(1,2)` repeated, with `b = 1 > 0`.
   The clause is false on an admitted map. Over ten maps and periods
   `<= 3` my count shows failures only for `a < 0` (`(-3,1)`, `(-3,-1)`,
   `(-5,3)`), agreeing with the reviewer's cause analysis.
4. **Finding 2 witness** (proof page, "every orbit value is a positive
   integer"; statement, "all data explicit positive integers" read with the
   proof's EXPLICITNESS clause): `(3,-7)`, `V=(1)`, `d=(1,2)`,
   `U=(1,2,1,1)`, class `3 mod 64` (brute force, four hits in four
   periods, one residue), `x_W = 7`, least positive member `n_0 = 3`,
   window orbit `3, 1, -1, -5, -11`. Depths at `p_1=0, q_1=1, p_2=2` are
   `2, 1, 3`: every clause holds (`2 >= 2 > 1`; exit `1 = v_1`;
   `3 >= 3 > 2`), and `x_{p_2} = -1 < 0`. Independently, `Syr_{a,b}` sends
   some positive odd `n < 200` negative exactly on the maps with
   `a < 0` or `a + b < 0` among those tried, supporting the reviewer's
   repair `a > 0, a + b > 0`.
5. **Finding 3, 4, 6, 7** witnesses (`(3,1)`, `V=(2,1)`, `d=(1,2,5)`
   giving exits `[2,2]`; gap `(1,1)` giving entry 8 and exit 2;
   non-expanding words; the positive-integer 2-cycle `35 -> 49 -> 35` on
   `(3,-7)`) reproduce in the reviewer's output and by hand.

Dependency standing at grading (live ledger, `collatz/lemmas.md` and
`collatz/standing.md` at `4b32b39b7`): L26 proved, tier 1,
`Collatz.L26.claim`, no stale mark -- unchanged from the frozen rows. L37
proved, tier 0 -- cited as terminology only, not consumed; not an (e)
citation. No tier-0 load-bearing citation. The reviewer's request that the
grader confirm the live ledger is discharged.

Grader observation sharpening Finding 5 (from L26's proof page, outside the
reviewer's read set): L26's (B2) "Affine window form" is stated and proved
for `3^L n + rho` only, that is for `(3,1)`. The L93 proof's (V1) step
invokes "the affine forms of L26" for general odd `(a,b)`. The general fact
is the same one-line induction with `3, 1` replaced by `a, b`, and the
reviewer proved it independently, so validity is unaffected; the proof page
should either prove it inline or restrict the citation (condition 2).

Grader observation (informational, no defect): when `x_W` is itself a
positive integer (for example `(3,-7)`, `V=(1,2)`, `x_W = 35`), `x_W` lies
in the exact-`V^m` class for a single-entry schedule and its entry depth is
`v2(0)`, infinite; the Conventions' "well-defined" depth admits this
infinite value. For `N >= 2` the connector letter excludes `x_W` from the
class, so no exit clause is affected.

Verifier-quotation check (grader's, not blind): the card's Standing
paragraph honestly says the earlier review left no record and warrants no
tier. Its sentence "The x_W sign parenthetical is scoped exactly (negative
exactly when b > 0 ...)" is now contradicted by Finding 1 and must be
reconciled at filing (condition 3).

## 4. Why PASS and not FAIL or WITHHELD

- Not FAIL: no defect in the review's coverage undermines the verdict.
  The reviewer attacked the whole statement including consequence and
  scope sentences, found real false clauses with exact rerunnable
  witnesses, and separated them correctly from the surviving load-bearing
  content. I reproduced both refuting witnesses and the surviving core
  independently.
- Not WITHHELD: every contract part and independence fact is present and
  holds. The one reproducibility blemish (leg E of `attacks.py`) concerns
  a probe no finding cites; the report's findings are all reproduced by
  the other legs and by my own code. It is handled as a filing condition
  rather than a void, because it neither introduces a false statement into
  the report nor removes a required part.

## 5. Conditions

1. Before the reviewer's code is retained under `evidence/verify/`, remove
   or repair leg E (`positivity_witness_3_minus5`) of `attacks.py` so the
   retained script exits 0, and edit the report's "independent legs A-E"
   line accordingly (in-place editing that keeps subject, scope, dates and
   verdict is permitted by the law). Retain `attacks.py`, `probes2.py`,
   `plants.py` and this grade with the report.
2. Integrator repairs, as a new revision of the card and proof page (not a
   retroactive edit of the reviewed bytes): restrict the sign remark to
   `a > 0` or drop it; restrict the orbit-positivity sentences (proof-page
   EXPLICITNESS clause and "Syr preserves positivity") to `a > 0,
   a + b > 0` or drop them, and make the statement's "all data explicit
   positive integers" unambiguous; qualify "genuine consecutive re-entries
   at any finite schedule" by `d_1 > v_1` or weaken "genuine"; qualify the
   appended paragraph's "runs verbatim" for gap words whose first letter
   is `v_1`; prove the affine window form inline for general odd `(a,b)` or
   restrict the L26 citation to what L26 states.
3. File this record under
   `collatz/theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/`
   citing revision `4b32b39b7`, the paths above, the report and this grade,
   with verdict **refuted-as-stated** on the frozen statement's side
   clauses and the surviving-fragment analysis preserved; reconcile the
   Standing paragraph (the "scoped exactly" sentence) and the Roadmap's
   tier-1 item in the same change. Status and tier are corrected to what
   the record warrants: tier 0; the frozen statement is refuted-as-stated
   on the two clauses named, with the depth theorem's clauses recorded as
   surviving the attacks.
4. No tier is asserted. A tier-1 assertion for a repaired statement
   requires a fresh review of the repaired frozen bytes under the full
   contract and a separate grade.
5. Reassess consumers that read the sign remark or the orbit-positivity
   clause (statement and proof sites as well as `depends_on`). The
   reviewer's analysis, which I confirm, is that no depth result read by
   consumers is affected; the integrator makes the consumer check.
