---
name: theory/g2_divergence/c1/L55_ancestry_first_decomposition
desc: |
  L55 (ancestry first decomposition): membership in Anc(1) is
  odd-part-determined -- Anc(1) is a disjoint union of full dyadic
  rays over its odd members; all backward branching lives on units
  (3 not dividing); exact ray-sum counting identity for the class
  0 mod 3; orbits of 3-multiples exit 0 mod 3 at exactly step
  v_2(n) + 1 and never return; Anc(1) = Z+ iff Units subset-of
  Anc(1). Zero-loss, sign-blind reduction frame. Proved; map: C,
  3n-1 mirror in-statement.
tags: []
sources: []
id: L55
statement: |
  Let C be the charter map on Z+ (C(n) = n/2 for even n, 3n + 1 for
  odd n), Anc(1) = {n in Z+ : C^k(n) = 1 for some k >= 0},
  oddpart(n) the largest odd divisor of n, v_2 the 2-adic valuation,
  R(m) = {2^k m : k >= 0} the dyadic ray over m, and
  Units = {n in Z+ : 3 does not divide n}. Then:
  (a) ODD-PART DETERMINATION: n in Anc(1) iff oddpart(n) in Anc(1);
  consequently Anc(1) is the disjoint union of the full rays R(m)
  over its odd members m.
  (b) BRANCHING LOCALIZATION: a node has an odd C-preimage exactly
  when it is == 4 (mod 6), hence == 1 (mod 3): every
  backward-branching node is a unit, and above any m with 3 | m the
  backward tree is exactly the ray R(m).
  (c) EXACT COUNTING IDENTITY for the class 0 mod 3: for every
  integer x >= 1, #{n <= x : 3 | n, n in Anc(1)} = SUM over
  {m <= x : m odd, 3 | m, m in Anc(1)} of
  (floor(log_2(floor(x/m))) + 1) -- an identity (both sides count
  the same disjoint rays), not an inequality.
  (d) EXIT LEMMA: let 3 | n and a = v_2(n); then C^i(n) == 0 (mod 3)
  for 0 <= i <= a, C^{a+1}(n) = 3 oddpart(n) + 1 == 1 (mod 3), and
  C^i(n) is a unit for EVERY i >= a + 1 (units are closed under C):
  the orbit leaves the class 0 (mod 3) at exactly step a + 1 and
  never returns.
  (e) UNIT REDUCTION AND EQUIVALENCE: for every n with 3 | n,
  n in Anc(1) iff the unit 3 oddpart(n) + 1 is in Anc(1); hence
  Anc(1) = Z+ iff Units subset-of Anc(1), and the residual set
  Z+ \ Anc(1), if nonempty, is a disjoint union of FULL rays R(m)
  over the odd m not in Anc(1), whose 3-multiple part is determined
  by its unit part. No mass is discarded anywhere: every clause is
  an identity or an equivalence. All five clauses hold verbatim for
  the 3n - 1 cousin map Cm with the unit landing class
  3 oddpart(n) - 1 == 2 (mod 3) (odd Cm-preimages require == 2
  (mod 6); units are Cm-closed). [map: C; 3n-1 mirror in-statement]
status: proved
tier: 1
lean: Collatz.L55.claim
depends_on: []
created: 2026-07-23T20:10:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/g2_divergence/c1/L55_ancestry_first_decomposition

[[theory/g2_divergence/c1/_index|..]]

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/_proof|_proof]]: Proof of L55 (ancestry first decomposition): (a) by odd-part
reduction and the ray partition of Z+, (b) by the preimage
criterion re-derived inline, (c) by exact ray counting at integer
arguments, (d) by unit closure under C, (e) by assembling (a) and
the one-step equivalence; the 3n-1 mirror by the same computations
with the landing class 2 mod 3.

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/_index|evidence/]]: Machine evidence for L55: the branching criterion, odd-part
determination, the exact ray-sum identity at multiple x, the exit
lemma with unit closure, and the unit reduction -- each run on
BOTH the charter map and the 3n-1 cousin, where membership is
genuinely mixed (the 5- and 17-cycle basins are exhibited). Exact
integer arithmetic; membership by orbit iteration with cycle
detection, never silent classification.

***

**Significance.** The exact first decomposition of the cover problem: the
conjecture Anc(1) = Z+ is reduced, at zero cost, to covering the units.
Clause (a) splits Anc(1) into full dyadic rays over its odd members; (b)
localizes all backward branching on the units, so above every 3-multiple
the backward tree is a bare ray; (c) turns that ray structure into an exact
counting identity for the class 0 mod 3 -- ancestor counting splits into
unit counting plus an exact ray sum driven by unit membership; (d) shows
orbits of 3-multiples leave the class 0 mod 3 at a computable step and
never return; and (e) assembles these into the equivalence Anc(1) = Z+ iff
Units subset-of Anc(1). The exactness is the point: nothing here is an
estimate, and no mass is discarded at any step -- in deliberate contrast to
difference-inequality bookkeeping, which is lossy at every level. The
depth grading of the unit side is
[[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]], which grades the odd
ancestors of 1 by backward depth, with exact depth-1 counts, an exact leaf
recursion at every depth and an explicit per-depth word bound.

**Conventions.** C is the charter map, named in-statement. Anc(1) is the
set of positive integers whose C-orbit reaches 1; the backward tree and
preimage structure it decomposes are those of the preimage
characterization (L12) and the ancestry graph structure (L13), filed in
this area's backward-tree cluster. R(m) for odd m partitions Z+ by
uniqueness of the odd part. floor(log_2 -) is the integer floor-log,
computed exactly via bit lengths.

**Honesty: what this claim does not say.** No clause asserts any density
statement: density-1 of Anc(1) is open and is distinct from stopping-time
density results. The ingredients (odd-part reduction, mod-3 orbit exit)
are elementary and folklore-level; the lemma-grade content is the
assembled exact statement, the identity (c) in checkable integer form, and
the equivalence (e) as the official zero-loss reduction of the cover
target. Nothing here is claimed as deep; it is claimed as EXACT.

**Sign discipline.** Every clause is sign-blind: the +1 of the map enters
none of (a)-(e), and the whole frame holds verbatim for the 3n-1 cousin Cm
(machine-checked with genuinely mixed membership -- Anc_Cm(1) provably
misses the cousin's 5- and 17-cycle basins, so the cousin has at least
three backward trees; never build on exactly-three). That is the frame's
point: it localizes where the sign MUST enter any completed cover --
membership of unit anchors in Anc(1), i.e. per-map orbit facts
(value-pinned anchoring) -- and nowhere else. A cover argument built on
this decomposition consumes the +1 only through anchor orbit facts.

**How to verify.** [_proof.md](_proof.md) is the complete argument,
self-contained: elementary manipulations of the map and of 2-adic
valuations, with the preimage facts re-derived inline. `evidence/main.py`
checks the decomposition, the branching criterion, the exit lemma, the
unit reduction, and the counting identity on both maps -- the cousin leg
exercises the identity with genuinely mixed membership -- in exact integer
arithmetic.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L55 as the cover problem's zero-loss first decomposition: the ray
partition that reduces Anc(1) = Z+ to covering the units, at the price
of value-pinned anchor facts]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md); machine evidence green in quick and full modes.
The declaration named in the `lean:` field, `Collatz.L55.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); no `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, and the tier stays as recorded below.
The card declares no dependency edges: the proof re-derives inline the
preimage facts filed as
[[theory/g2_divergence/c1/L12_preimage_characterization/_index|L12]] and
the ray identity above 3-multiples filed as
[[theory/g2_divergence/c1/L13_ancestry_graph_structure/_index|L13]](c),
and cites them as context only. It consumes no content from L14's window
machinery either, which the old registry row's dependency note named: the
counting identity here is elementary ray arithmetic. Tier 1 on a filed
record: the whole statement, proof and evidence as of 2026-09-18
survived an independent fresh-context
refutation-charge review (reviewer: fresh-context session, Claude Fable
5.1; verdict **refutation-failed**), graded **PASS** with tier 1 asserted
by a separately spawned fresh-context grader (Claude Fable 5.1), distinct
from author and reviewer; the record -- report, grade, the reviewer's
attack leg with its two recorded logs, the seven planted controls with
their driver and recorded log, and the grader's spot-check with its
output -- is retained under
[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and
the grader by role and model, and the dependency rows read; this card
records the tier citing that grade (`grade.md`) and the report
(`report.md`) and asserts none of its own. The review restated all five
clauses, the meta clause and the 3n - 1 mirror; re-derived by hand the
per-ray count behind (c) (the floor step), the one-step equivalence and
residual description in (e) and the never-returns half of (d), and found
that (c) at every x is exactly (a) restricted to 3-multiples in counting
form; by machine, with membership decided per orbit by Brent cycle
detection and no shared table, tested ray homogeneity, the forward
ancestry of every 3-multiple against its ray, the exit-step set identity
and the residual structure to 60000 on both maps, the (c) identity at
every integer x in [1, 5000] by explicit ray enumeration and at every
power-of-two crossing to 60000, and the preimage sets by brute force to
2500; reran the author evidence in both modes and planted seven controls
on it, each caught (exit 1, the seventh by the raise on cap exhaustion).
The grader re-derived (a)-(e) and the mirror, diffed the extraction
against the frozen bytes, ran a third route (`spotcheck.py`: color-walk
membership, halving floor-log, (c) at every x <= 3000, (e) as an exact
set equality), reran the evidence and the attack leg, and diffed the M3
control against the frozen `main.py`. Four findings, none load-bearing, are
recorded on the record page, the first applied as described below and
the others not: as reviewed, item 5 of the `evidence/main.py` docstring
names a check of the equivalence's two sides that the program does not
contain (the evidence index makes no
such claim; the reviewer's own leg confirms the equivalence on both
maps); the charter-map legs (a), (c) and (e) cannot fail within the
checked range, every n <= 200000 being a member, so their teeth come
from the cousin leg and its mixedness check (observation); `is_cm_cycle`
has no step cap, so on a divergent input it would hang rather than
misclassify, its two inputs being fixed and terminating (cosmetic); and
"verbatim" in the mirror clause means after the substitutions the
parenthetical itself names (wording). The reviewer disclosed, outside
the extraction and the law pages, the four `tools` modules the evidence
imports, three git identity commands whose only content output was one
commit subject line, and five recent commit subjects seen in its
starting context, none concerning L55; the grader read the four modules
(shared utilities, no L55 content), ruled the read set exactly disclosed
and the git output immaterial, and ruled that the overlap of one attack
(the (c) sweep at every x in [1, 5000]) with the earlier retained leg
below indicates no exposure (a natural cap for a quadratic leg; no
figure, parameter or phrase shared); the record's filing page states
these rulings. The acceptance applies to the statement field,
[_proof.md](_proof.md), `evidence/_index.md` and `evidence/main.py` as
they stood on 2026-09-18. The statement field and [_proof.md](_proof.md)
are that text. `evidence/main.py` differs from it only in docstring item
5, which no longer carries the unimplemented sentence on the
equivalence's two sides (Finding 1), and `evidence/_index.md` only in a
sentence disclosing that change: a docstring-only change with no
mathematical check altered, which under the grade's fourth condition
leaves the acceptance in force. Otherwise, since that date this folder
has changed only in this card's tier line, `depends_on` line, `updated:`
stamp and body, the `verify/` row and `updated:` stamp in
`evidence/_index.md`, the record's row, lane paragraph, `desc:` field
and `updated:` stamp in `evidence/verify/_index.md`, and the added
record. Dependency reading: the grade's first condition read L12 and L13
proved, tier 1, with no `standing: stale` mark in the live ledger as of
2026-09-18 and at filing, each on its own filed record (L12 at
`refutation_review/`, L13 at `refutation_review/` under their cards'
`evidence/verify/`); neither is load-bearing, as the report's dependency
section finds, the proof re-deriving the preimage facts and the ray
identity inline, so neither is a premise of this acceptance. An earlier
fresh-context review's robustness note is folded into the evidence: its
two walk loops carry the same raise-on-exhaustion step bound as the
membership table
(`is_cm_cycle`, on its two fixed inputs, carries none: the third
finding above). That earlier review's second-route harness is
retained verbatim under
[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier.

## Roadmap

Nothing mathematical is open; a zero-loss reduction frame of identities
and equivalences, with an earlier review's one robustness note folded
in. Open:

- [x] Tier 1: filed at `evidence/verify/refutation_review/` --
  the subject revision and paths, the fresh-context reviewer's report
  with its restatement, attacks and verdict refutation-failed, the
  reviewer's attack leg and seven planted controls with their recorded
  logs, the grader's spot-check with its output, and the grade PASS by a
  grader distinct from author and reviewer.
- [ ] The review's remaining non-blocking evidence repair, an edit to a
  reviewed byte to be disclosed on the standing line and in
  `evidence/_index.md` when made, as the grade's fourth condition says:
  cap `is_cm_cycle` so that a divergent input fails instead of hanging
  (Finding 3). Not required for the tier; the statement and proof are
  unchanged either way.
