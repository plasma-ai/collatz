---
name: theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill
desc: |
  L33 (T-minus cycle-exclusion kill): Lemma M -- every mixed-offset
  arithmetic system of Level M (with nondegeneracy) lies in class A
  with the tight no-loss form of Ax3 -- and the 3n-1 system is a
  member with three disjoint cycles and an infinite non-reaching-1
  set, so no consequence of Ax1-Ax3 excludes nontrivial cycles or
  forces a unique attractor. Proved; map: Level-M shortcut systems;
  T and T-minus are members.
tags: []
sources:
  - https://arxiv.org/pdf/math/0309224
id: L33
statement: |
  Fix j >= 1 and a map b from the odd residues mod 2^j to odd
  integers. The mixed-offset system T_b : N -> N is T_b(n) = n/2 for
  n even and T_b(n) = (3n + b(n mod 2^j))/2 for n odd, subject to
  (WD): T_b(n) in Z_{>=1} for all n, and, when j >= 2, to (Nd)
  nondegeneracy: r |-> (3r + b(r mod 2^j))/2 mod 2^j is injective
  from the odd residues mod 2^{j+1} to Z/2^j. Level M is the class
  of such systems, with structure maps s = id, pi(n) = n mod 2.
  Then: (a) (Lemma M) every Level-M system is a (2,3) parity system
  in the sense of L32, with C0 = 1, C1 = (1 + max_r |b(r)|)/2,
  C2 = 2^j + 1, and Ax3 holds in the strong form |count(w, N) -
  N 2^(-k)| <= 2^j + 1 for ALL k -- no depth restriction, no N^(1/2)
  loss. (b) T_minus (j = 1, b = -1; the 3n-1 system in shortcut
  form) is a member with three pairwise-disjoint cycles in Z_{>=1}
  -- {1}, {5, 7, 10}, and the 11-cycle {17, 25, 37, 55, 82, 41, 61,
  91, 136, 68, 34} -- and its non-reaching-1 set B(T_minus) is
  infinite (it contains {5 2^m : m >= 0}). (c) Consequently, no
  statement Q that holds in every member of class A entails, over
  members whose point set lies in Z_{>=1} and contains 1, that the
  non-reaching-1 set is empty, nor that the system has a unique
  cycle -- refuted at the single member T_minus, where every such Q
  holds while B(T_minus) is infinite with three disjoint cycles. In
  particular the derived statistics L32(i)-(ii), which DO hold for
  T_minus, cannot exclude nontrivial cycles for the genuine map.
  [map: Level-M mixed-offset systems in shortcut normalization;
  genuine T (j = 1, b = +1) and T_minus (j = 1, b = -1) are members]
status: proved
tier: 1
lean: Collatz.L33.claim
depends_on:
  - L32
created: 2026-07-23T20:40:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill

[[theory/g2_divergence/b2/_index|..]]

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_proof|_proof]]: Proof of L33: Lemma M by finite-level maps (well-definedness,
per-parity bijectivity via (Nd), the 2^j word-count induction,
axiom bookkeeping with the tight all-depths Ax3), the 3n-1
witness by exact orbit arithmetic, and the no-go consequence by
entailment at the single member T_minus.

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/_index|evidence/]]: Machine evidence for L33: exhaustive Lemma-M word counts on
residues for T, T_minus, and mixed (Nd) systems at j = 2 and j = 3
(all depths to 9), the degenerate negative control breaking without
(Nd), the three T_minus cycles and the {5 * 2^m} non-reaching-1
family by exact orbit arithmetic, and the tight Ax3 checked
directly on integer ranges against the level-map prediction.

***

**Significance.** This is the witness half of the class-A no-go for the
CYCLE component of the bad set, and the area's formalization of the
cousin test. [[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] proves
Terras/Korec-grade statistics from Ax1-Ax3 alone; this claim exhibits an
honest arithmetic member -- the 3n-1 system, not an abstract
construction -- that carries all those statistics while owning three
disjoint cycles and an infinite non-reaching-1 set. The consequence (c)
is the constraint-atlas entry: any mechanism whose inputs are
consequences of Ax1-Ax3 is sign-blind (it cannot tell +1 from -1), and
sign-blind mechanisms provably cannot exclude nontrivial cycles. A
winning cycle-exclusion argument must FAIL on 3n-1 -- it must consume
the sign of the offset, which is exactly what the Diophantine cycle
machinery does and what fixed-level congruence data provably do not.

**The tight Ax3 is the separating datum.** Lemma M gives Level-M
members Ax3 with constant error 2^j + 1 at EVERY depth -- no N^(1/2)
loss, no depth window. Arithmetic members are therefore far inside the
class boundary; the N^(1/2) slack of L32's Ax3 is consumed by the
ghost ray of L34, whose Ax3 is this tight j = 1 form plus the
logarithmic ghost count, while the two-track members of L49 carry Ax3
with uniform O(1) error at every depth and consume none of it. Lemma M
also supplies the class-A side of the rigidity contrast on L35
(periodic itinerary forces periodic orbit in Level M); the rigidity
proof itself needs only (WD) and consumes 2-adic affine integrality --
a Level-M resource invisible to class A.

**Honesty and scope.** Statement (c) is about proofs FROM THE AXIOMS;
it does not restrict sign-sensitive arguments (3n-1's nontrivial cycles
mirror negative 3n+1 cycles, and the Diophantine cycle machinery
distinguishes the signs). The 5n+1 map is NOT a member of class A (its
odd branch violates Ax2's multiplier-3/2 geometry), so nothing here
speaks to it -- the class boundary itself encodes (2,3) vs (2,5). The
witness's exceptional set here is the cycle component of B; the
divergence component is the separate witness on L34 (ghost-ray
divergence). And the statistics are consistent throughout: L32 applies
to T_minus, and every element of its nontrivial cycles except the cycle
minimum has finite stopping time (sigma(10) = 1 -- one step from 10 dips
to 5), while the cycle minima 1, 5 and 17 have sigma = infinity (a
cycle's minimum never drops below itself) and the infinite family
{5 2^m : m >= 1} has sigma = 1; the minima are a finite set, so L32(i)'s
density-1 statement is untouched. Finite stopping time constrains size
dips, not attractor membership; that is the precise sense in which
stopping-time statistics are blind to cycles.

**How to verify.** [_proof.md](_proof.md) proves Lemma M by three
finite-level steps (level maps tau_m, per-parity bijectivity, the 2^j
word-count induction) plus the axiom bookkeeping, then part (b) by
exact orbit arithmetic and part (c) by one-line entailment logic.
`evidence/main.py` checks the word-count claim exhaustively for T
(b = +1), T_minus (b = -1), and genuinely mixed j = 2 and j = 3 systems
satisfying (Nd), for all depths k <= 9; runs a DEGENERATE j = 2 control
(b(1) = 1, b(3) = 3, whose (Nd) images collide mod 4 though the offsets
do not) and confirms the uniform count breaks -- so (Nd) is not
removable; verifies the three cycles, their disjointness,
the {5 2^m} family, and the direct-count form of Ax3 on integer ranges.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L33 as the cycle-face witness of its statistics no-go: the honest 3n-1
member that makes class-A mechanisms provably sign-blind]].

**Standing.** Proved at tier 1 by the self-contained argument in
[_proof.md](_proof.md). The strongest recorded attack -- hunting a
Lemma-M break at depths and levels beyond the machine-checked range --
is preserved as a walled door: the induction is uniform in k and j, and
the degenerate control shows the (Nd) hypothesis is exactly where the
theorem would break if it could. The whole statement survived an
independent fresh-context refutation-charge review as of 2026-09-18
(reviewer: fresh-context session, Claude Fable 5.1; verdict
**refutation-failed**), graded **PASS** by a separately spawned
fresh-context grader (Claude Fable 5.1), distinct from author and
reviewer; the record is retained under
[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer
and the grader by role and model, the grade's four conditions, and the
dependency row as read and as live. The review ran fourteen attacks:
Step 1's level-map identity and both injectivity cases of Step 2
re-derived (the (Nd) case through the clause the proof compresses, that
the tau_m-image of r reduced mod 2^j is the (Nd)-image of
r mod 2^(j+1)) and checked by brute force on 28 (Nd) tables at j = 1..5
with 12 non-(Nd) controls; the Step 3 induction re-derived uniformly in
k and j and confirmed by direct integer iteration over full periods,
the controls breaking uniformity by k <= 4; the strong Ax3 at
non-multiples of 2^(k+j) (error strictly below 2^j); the constants and
the class-A tuple requirements against L32's exact axioms; the cycles,
their disjointness, (WD) and the {5 2^m} family by exact arithmetic;
(c) as an entailment over the model class with no escaping Q; the "in
particular" sentence; the statement's edge cases; the one-way
consumption of L32; and the author evidence rerun in both modes with
four planted controls, all caught. The grader re-derived Steps 1-4, (b)
and (c), reran the evidence, the reviewer's checks and the controls,
and ran its own integer-route checks on tables the reviewer did not use
(an exhaustive j = 2 sweep of all 54 (WD) offset tables with odd
offsets in [-9, 9]; a searched (Nd) table at j = 4 with at least five
distinct offsets, seven in the table found). Five findings, none
touching clauses (a)-(c), the constants or the map convention. Finding 1
(medium, not load-bearing) found a false sentence in this card's Honesty
and scope paragraph and in the proof's consistency remark: the
nontrivial cycles do not "live inside the finite-stopping-time set",
since every cycle minimum has sigma = infinity (sigma(1) = sigma(5) =
sigma(17) = infinity); only the non-minimal cycle elements have finite
sigma, and the infinite family {5 2^m : m >= 1} has sigma = 1. Per the
grade's second condition both sentences are corrected in place in this
filing. The parenthetical that repeated the sentence on the leg-5 line
of the `evidence/main.py` docstring, which the grade's conditions do not
name and the filing left as reviewed, is also dropped (a docstring edit
outside those conditions; no check changes). The current text therefore
differs from the reviewed text of 2026-09-18 by exactly those three
corrections of Finding 1's sentence -- this card's Honesty and scope
paragraph (card body, not the statement field), the consistency remark
closing [_proof.md](_proof.md) (marked not needed for the proof) and the
leg-5 docstring line of `evidence/main.py` -- and by nothing else: since
that date this folder
has changed only in those three edits, this card's `tier:` line,
`updated:` stamp, Standing and Roadmap, the correction of this card's
separating-datum paragraph (unreviewed card body: the N^(1/2) slack is
consumed by L34's ghost ray, not by L49's members, and L35's rigidity
proof uses (WD) and integrality, not the tight Ax3), the correction of its
How to verify gloss of the degenerate control (unreviewed card body: the
(Nd) images collide mod 4, not the offsets 1 and 3; the same wording in
`evidence/main.py` is a reviewed byte and stands), the `updated:` stamp
and a separator line of `_proof.md`, the `verify/` row and `updated:`
stamp in `evidence/_index.md`, and the added `evidence/verify/` record. The
grade's PASS is the tier-1 acceptance: this card cites the grade
(`grade.md`) and the report (`report.md`) and asserts no tier of its
own. It applies to the statement field with its scope paragraph,
`_proof.md`, `evidence/_index.md` and `evidence/main.py` as they stood
on 2026-09-18; the statement field and the prose of `evidence/_index.md`
are the reviewed bytes, `_proof.md` is the reviewed text except for the
disclosed remark, and `evidence/main.py` is the reviewed text except
for the disclosed docstring line. Findings 2-4 (low, not
load-bearing, recommended and not applied: write T_b : Z_{>=1} ->
Z_{>=1}; separate "B(T_minus) is infinite" from "three disjoint cycles"
in (c); add one N not divisible by 2^(k+j) to evidence leg 4) and
Finding 5 (nit: Step 2's "self-map" is a map between two sets of equal
size) stand as findings on the record page and as open Roadmap items;
each is an edit to a reviewed byte, disclosed here when made. The
grade's first condition: L32, the only cited premise, is load-bearing
only for the "in particular" sentence of (c) and stood at tier 1 with no
stale mark in the live ledger at this filing; if L32 later falls to tier
0 for want of a retained record this acceptance stays in force and this
card discloses L32's live standing; if L32 is refuted or its proof
fails, L33 becomes stale. An earlier review described on this card
(the statement audited clause by clause against the
row of record, every proof step re-derived, the evidence
mutation-tested, and four original attacks: exhaustive T_minus orbit
classification to 10^6 with stray-cycle detection, Lemma M at mixed j =
3 and j = 4 systems by a full-period counting method, a degenerate j = 3
control, and L32's finite-N counting display on T_minus at 10^6; its one
precision finding, machine coverage of mixed systems stopping at j = 2,
repaired in the evidence by the j = 3 sweep) left no retained record and
conferred no tier; the text it described is part of what this record
reviewed. The declaration named in the `lean:` field,
`Collatz.L33.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); it
states Lemma M, the 3n-1 witness and the no-go consequence in full and proves
them by the steps of [_proof.md](_proof.md), and its proof uses
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]]'s Lean
declaration for the statistics of the "in particular" sentence. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, and the tier stays as recorded.

## Roadmap

Nothing mathematical is open: the no-go, the filed review, and the
walling of its lone recorded attack
([[research/g2_divergence/b2/tminus_cycle_exclusion_kill_l33/doors/untested_level_break/_index|untested_level_break]],
(Nd) shown sharp by the degenerate control) are folded into the standing prose.

- [x] Tier 1: filed at `evidence/verify/refutation_review/` --
  the subject date and paths, the fresh-context reviewer's report
  with its restatement, fourteen attacks and verdict refutation-failed,
  the reviewer's program and four planted controls with outputs captured
  at filing, and the grade PASS by a grader distinct from author and
  reviewer, with the two in-place corrections its second condition
  required made and disclosed in Standing.
- [ ] The review's non-blocking repairs, each an edit to a reviewed byte
  to be disclosed on the standing line when made: write
  T_b : Z_{>=1} -> Z_{>=1} in the statement, which (WD) and the Ax1 step
  already force (Finding 2); separate "B(T_minus) is infinite" from
  "three disjoint cycles" in (c), since {1} is not in B (Finding 3); add
  one N not divisible by 2^(k+j) to evidence leg 4, whose N = 2^12 and
  2^16 make the rounding term identically 0 (Finding 4); and call
  Step 2's odd branch a map between two sets of equal size, not a
  self-map (Finding 5). None affects the verdict.

## Research

Approaches and exploratory work concerning L33 are collected in
[[research/g2_divergence/b2/tminus_cycle_exclusion_kill_l33/_index|its research collection]].
