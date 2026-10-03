---
name: theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review/grade
title: 'Grade: L55 ancestry first decomposition, refutation-charge whole-claim review'
desc: |
  Grade of the L55 refutation-charge whole-claim review as of
  2026-09-18T14:25:53Z by a separately spawned fresh-context session
  (Claude Fable 5.1): contract and independence checks (extraction diffed
  against the frozen bytes, content test against the excluded earlier leg),
  hand re-derivations of (a)-(e) and the mirror, a third-route spot-check,
  reruns of the author evidence and the reviewer's leg; grade PASS, verdict
  refutation-failed confirmed, tier 1 asserted with four filing conditions.
tags: []
sources: []
created: 2026-09-18T21:00:00Z
updated: 2026-09-18T21:00:00Z
---

# Grade: L55 ancestry first decomposition, refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Distinct
from the author and from the reviewer; given only this grading assignment.

- Report graded: `report.md` in this folder
  (`collatz/theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review/report.md`;
  reviewer legs `attacks.py`, `planted_controls.sh` and the logs, in the
  same folder).
- Subject: L55 frozen on 2026-09-18T14:25:53Z, read in a read-only worktree
  of the repository as it stood on that date, with a clean tree.
  Repository-relative paths (wiki root
  `collatz/`): `theory/g2_divergence/c1/L55_ancestry_first_decomposition/`
  `_index.md` (statement field, Conventions and Honesty paragraphs),
  `_proof.md`, `evidence/_index.md`, `evidence/main.py`; premise statement
  fields of `theory/g2_divergence/c1/L12_preimage_characterization/_index.md`
  and `theory/g2_divergence/c1/L13_ancestry_graph_structure/_index.md`; the
  L12 and L13 rows of `collatz/standing.md`.
- Law read: `wiki/verification.md` (whole page) and `wiki/anatomy.md` Tiers
  section, both as of 2026-09-18T14:25:53Z.

## Grade

**PASS.** Verdict of the report: refutation-failed. The report meets the full
report contract, its independence record is intact, and its verdict is
warranted by the checks below.

## Tier asserted

**Tier 1.** Under `wiki/verification.md` ("Independence and the assignment"
and "Grading and claim standing"), a PASS grade on a refutation-charge
whole-claim review whose verdict is refutation-failed is the tier-1
acceptance. This grade is that acceptance for L55 as of
2026-09-18T14:25:53Z. The card records the tier citing this grade and
asserts none of its own.

## 1. Contract check (every part present)

- Subject block: reviewer role and independence facts; frozen revision (short
  and full id); extraction folder and the repository-relative paths it was
  taken from; claim scope and convention; reviewer code location and rerun
  instructions with timings. Present.
- Independence section: separation from authorship, allowed versus actually
  read material, frozen subject unchanged (commit resolves, paths match,
  `tools/` unchanged), no excluded communication or search exposure. Present.
- (a) Restatement in the reviewer's words with all quantifiers, the meta
  clause ("every clause is an identity or an equivalence"), the 3n - 1 mirror
  clause with its named substitutions, and the scope paragraph. Present and
  faithful: I compared it clause by clause against the frozen statement
  field.
- (b) Checklist verdicts: all seven canonical failure modes, all twelve named
  patterns, and the Collatz-specific 2-adic item each carry an explicit
  verdict (present / not present / inapplicable, with reason). "Verifier
  quotations" is correctly left to the grader, as the law directs. Present.
- (c) Weakest steps: three re-derived (the floor step in (c); the one-step
  equivalence and residual description in (e); the never-returns half of
  (d)). Present.
- (d) Strongest attack: the every-x test of (c) on the cousin map by a route
  disjoint from the author's, plus the forward test of the backward-tree
  identity; the reason it could not succeed is explained. Present.
- (e) Dependencies: L12 and L13 read from the frozen standing rows, proved,
  tier 1, no stale mark; the proof's inline re-derivations checked against
  L12's and L13's frozen statement fields; the consumed-row list confirmed
  complete against the frozen bytes. Present.
- Numbered findings (four, none load-bearing), verdict spelled in full,
  limitations (five), independence facts. Present.
- Attacks: ten reviewer legs (A1-A10), seven planted controls (M1-M7) on the
  author's program, and reading attacks on statement, proof and mirror.
  Present.

## 2. Independence check

- The report discloses its read set exactly: the extraction folder, the two
  law pages, and four `tools/` files (`tools/__init__.py`,
  `tools/core/__init__.py`, `tools/core/dyadic.py`, `tools/core/harness.py`)
  that the evidence imports. I read those four files: they are shared
  utilities (`v2`, `odd_part`, `Checker`, `evidence_parser`) and contain no
  L55 content (`grep L55 tools/` is empty). They are required inputs of the
  evidence, inside the code subject. Three git identity commands
  (`cat-file -t`, `log -1`, `diff --stat -- tools/`) printed only the
  commit's subject line, which does not concern L55. No card outside the
  extracted paragraphs, no research page, no `evidence/verify/`, no prior
  review or grade, no tree search, no messages, no delegation. The report
  says "two" plumbing calls and lists three; a slip in counting, with no
  independence consequence.
- Extraction fidelity: I diffed the extraction against the frozen bytes.
  `_proof.md` and `evidence/main.py` are byte-identical to the worktree. The
  extraction's `evidence/_index.md` differs only by the removed `verify/`
  paragraph, as the law requires. `statement.md` carries exactly the card's
  statement field, Conventions paragraph and Honesty paragraph (all three
  string-identical to the card) and `depends_on: [L12, L13]`; no Standing,
  Status, Roadmap, Significance, Sign-discipline or How-to-verify text
  leaked into it.
- Content test: nothing in the report could only have come from excluded
  material. I read the retained prior leg `evidence/verify/main.py` (excluded
  from the reviewer's subject) and compared it with the reviewer's
  `attacks.py`: different membership oracle (Brent cycle detection versus a
  memoised path walk), different ray count (explicit doubling versus a
  power-of-two loop), different (b) route (brute force over y <= 2x versus
  forward inversion), and legs the prior harness does not have (forward
  ancestry of every 3-multiple, the exit-step set identity, the residual
  set equality, the equivalence's truth-value comparison, planted controls).
  Both harnesses sweep (c) at every x in [1, 5000]; 5000 is a natural cap for
  a quadratic leg, and no figure, parameter or phrase from the prior leg or
  the card's Standing text (m <= 99, k <= 11, 5 * 10^5, 335,807, 10^6
  closure, "forward inversion") appears in the report. Independence holds.

## 3. Mathematical check (not taken on trust)

Re-derived by me from the frozen statement and proof:

- (a) With a = v_2(n), C^i(n) = n / 2^i for i <= a and C^a(n) = oddpart(n);
  the prefix values are even, so 1 lies in the orbit of n iff it lies in the
  orbit of oddpart(n). Rays over odd m partition Z+ by uniqueness of the odd
  part. Both directions and the disjoint-union consequence hold.
- (b) The C-preimages of x are 2x, plus y = (x - 1)/3 iff that is an odd
  positive integer, iff x == 4 (mod 6); 4 == 1 (mod 3). Above 3 | m, induction
  on the ancestor depth k gives every ancestor is 2^k m because 2^k m == 0
  (mod 3) never has an odd preimage. I note this induction needs no
  non-periodicity hypothesis (the reviewer's remark that (d) "supplies" one
  is over-cautious and harmless).
- (c) Load-bearing step one. For odd m <= x, #{k >= 0 : 2^k m <= x} =
  #{k : 2^k <= floor(x/m)} = floor(log_2 floor(x/m)) + 1, because 2^k is an
  integer and 2^L <= F < 2^{L+1} has exactly L + 1 solutions k in [0, L];
  m > x contributes nothing and is excluded from the sum. 3 | 2^k m iff
  3 | m. Summing over the disjoint rays counts the left side exactly, for
  every integer x >= 1 (both sides 0 for x = 1, 2).
- (d) n / 2^i is a 3-multiple for i <= a since 3 | oddpart(n);
  C^{a+1}(n) = 3 oddpart(n) + 1 == 1 (mod 3); units are closed (even u: 3 | u/2
  would force 3 | u; odd u: 3u + 1 == 1 (mod 3)); so the orbit is in the units
  for all i >= a + 1.
- (e) Load-bearing step two. For odd m: m in Anc(1) iff C(m) in Anc(1)
  (m = 1: C(1) = 4 -> 2 -> 1; k >= 1: shift the index; converse by the orbit
  passing through C(m)). With (a): for 3 | n, n in Anc(1) iff
  3 oddpart(n) + 1 in Anc(1), a unit. Hence Units subset-of Anc(1) implies
  every 3-multiple is a member and Anc(1) = Z+; the converse is trivial. The
  residual is the union of full rays over odd nonmembers by (a), and its
  3-multiple part is {3 | n : 3 oddpart(n) + 1 in the unit part}.
- Mirror: the odd Cm-preimage y = (x + 1)/3 is odd positive iff x == 2
  (mod 6); odd unit u gives 3u - 1 == 2 (mod 3); Cm(1) = 2 -> 1 handles m = 1;
  (a), (c), (e) go through unchanged with Anc_Cm(1). The "verbatim" wording
  with the parenthetical substitutions is exact enough to reconstruct the
  mirror statement (reviewer Finding 4, agreed, wording only).

Reruns, all from the frozen worktree with `PYTHONDONTWRITEBYTECODE=1` and
`PYTHONPATH` set to the worktree, leaving it clean:

- Author's evidence `evidence/main.py --quick`: exit 0, ALL CHECKS PASS
  (14 checks), 0.5 s wall. `evidence/main.py`: exit 0, ALL CHECKS PASS
  (14 checks), 5.8 s wall (index says ~3.5 s; machine variation).
- Reviewer's `attacks.py 3000` (all legs including the quadratic ones):
  ALL ATTACKS SURVIVED, exit 0.
- Reviewer's M3 mutant: I diffed `mut/m3.py` against the frozen
  `main.py`; exactly line 77 changed (`anc[n] = False` -> `anc[n] = True`),
  so the planted control is as the report describes. The line
  "M3 sed did not apply" in `planted_controls.log` is a false alarm from the
  script's own occurrence-count check (three matches, not two); the mutant
  fails the mixedness leg as reported.
- My own spot-check (`spotcheck.py 3000`, filed beside this grade; a third
  route: colour walk membership, halving-based floor-log, (c) at every
  x <= 3000 against a directly enumerated left side, (e) as an exact set
  equality of the 3-multiple residual with the landing preimage of the unit
  residual, the one-step equivalence for every odd m including m = 1, (b) by
  solving 3y +- 1 = x, and (d) as the exit-step set identity): no
  discrepancy on either map (cousin: 998 members of 3000, |U| = 1341,
  |T| = 661).

Findings confirmed: Finding 1 (docstring item 5 names a check the program
does not contain) is correct; the eight per-map checks plus two cousin checks
are as the report lists. Finding 2 (charter-map legs (a), (c), (e) cannot fail
in range) is correct and correctly classed as an observation. Finding 3
(`is_cm_cycle` uncapped, on two fixed terminating inputs) is correct. None is
load-bearing.

Grader-side checks outside the reviewer's subject:

- Verifier quotations on the card's Standing paragraph: the paragraph
  describes an earlier fresh-context review whose harness is retained under
  `evidence/verify/` "without a report or grade, so it confers no tier". I ran
  that leg (`evidence/verify/main.py`): exit 0, and it prints 335807 cousin
  nonmembers <= 500000, matching the card's figure; the retained leg's five
  legs match the card's description. The card's tier 0 is consistent with
  that sentence. No absent or reversed ruling.
- The card sentence "the evidence's two remaining unbounded walk loops now
  carry the same raise-on-exhaustion step bound" is true of the two loops it
  refers to (the (d) walk and `member`), but `is_cm_cycle` remains uncapped;
  a reader could infer every loop is bounded. Observation for the integrator,
  in line with reviewer Finding 3.
- Dependency standing: as of 2026-09-18T14:25:53Z and in the live ledger of
  the main checkout at grading time (as of 2026-09-18T19:46:23Z), L12 and
  L13 stand proved, tier 1, no stale mark. The frozen proof cites L12 and
  L13 and nothing else; the statement field cites no claim; the Conventions
  paragraph cites L12 and L13; `depends_on` is `[L12, L13]`. The
  consumed-row list is complete.

## Conditions

1. At filing, confirm in the live ledger that L12 and L13 remain proved at
   tier >= 1 with no `standing: stale` mark (true as of
   2026-09-18T14:25:53Z and on main as of 2026-09-18T19:46:23Z when this
   grade was written).
2. Retain the report and the reviewer's independent legs (`attacks.py`,
   `planted_controls.sh`; the logs may accompany them) under the claim's
   durable verification home `evidence/verify/`, with the scratch paths
   replaced by repository-relative paths so the rerun instructions resolve
   from a clone, and with the harness mention ("environment banner") and
   scratch paths removed per the durable-evidence rule. A scratch-only copy
   does not satisfy the recomputation requirement.
3. The card records the reviewer and grader by role and model (reviewer:
   fresh-context session, Claude Fable 5.1; grader: separately spawned
   fresh-context session, Claude Fable 5.1), cites this grade and the frozen
   subject's date (2026-09-18T14:25:53Z), and asserts no tier of its own.
   Reconcile the Standing paragraph and close the Roadmap item in the same
   change; the earlier retained leg keeps its "no report or grade"
   description.
4. This acceptance applies to the frozen bytes of 2026-09-18T14:25:53Z. If
   the integrator applies Finding 1 (remove or implement docstring item 5)
   or Finding 3 (cap `is_cm_cycle`), the card's standing line must say the
   current evidence text differs from the reviewed text and that the change
   is a docstring or bound-only change with no mathematical check altered.
   Without such a note, leave `main.py` as reviewed.
