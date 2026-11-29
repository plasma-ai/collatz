---
name: theory/g2_divergence/bx/L97_backward_tree_floor
desc: |
  L97 (backward tree floor): the backward-counting engine -- in any
  class-A member with the level-2 package BX(eps, 2), the backward
  tree of every non-periodic unit-label root has at least
  (1/2)(x/s~(root))^(1/4) points of size <= x. Applies to genuine T
  (root 8) and to EACH T_minus attractor (roots 2, 14, 50); the
  engine is eps-uniform, so Ax1-Ax3 + BX can never prove "unique
  attractor" or "no nontrivial cycles". Proved; map: class-A
  shortcut systems.
tags: []
sources:
  - https://arxiv.org/pdf/math/0309224
id: L97
statement: |
  Let S = (X, T, s, pi) be a (2,3) parity system (class A in the
  sense of L32) with branch constant C1, satisfying BX(eps, 2) --
  the backward package of L96 at levels 1 and 2. Write
  s~ := s + 2 C1 and Anc(u) := {z : T^m(z) = u for some m >= 0};
  call u non-periodic if T^m(u) != u for all m >= 1, and unit-label
  if lambda_1(u) != 0 in Z/3. (i) (Engine floor.) For every
  non-periodic unit-label u0 and every real x >= s~(u0):
  #{z in Anc(u0) : s(z) <= x} >= (1/2) (x / s~(u0))^(1/4).
  (ii) (Axiom subset.) The proof consumes exactly Ax2 (via the size
  windows), BX1, BX3, and BX0 + BX2 at levels 1-2; Ax1 and Ax3 are
  not used, and no axiom is needed at any level k >= 3.
  gamma = 1/4 = log 2 / log 16 is the worst-case-steering exponent
  (steering radius 3, from the mod-9 doubling 6-cycle); it is not
  the method's optimum. (iii) (Applications: both signs, every
  attractor.) Genuine T (eps = +1, C1 = 1, s = id) with root
  u0 = 8: #{n <= x : n reaches 8} >= (1/2)(x/10)^(1/4), and since
  8 -> 4 -> 2 -> 1 the same floor holds for reaching 1. T_minus
  (eps = -1, C1 = 1): each of the three attractors carries the
  floor via one off-cycle unit-label root each --
  #{n <= x : n reaches 2} >= (1/2)(x/4)^(1/4) for {1},
  #{n <= x : n reaches 14} >= (1/2)(x/16)^(1/4) for {5, 7, 10},
  #{n <= x : n reaches 50} >= (1/2)(x/52)^(1/4) for the 11-cycle at
  17, and each Anc(root) lies inside its attractor's basin.
  (iv) (Sign-insensitivity and the no-go corollary.) The engine is
  eps-uniform: every constant in (i) is independent of eps, and the
  mod-9 steering tables for eps = -1 are the mirror of eps = +1
  with the same worst distance 3. Consequently no statement
  provable from Ax1-Ax3 + BX(eps, K) alone -- for any K and any
  unit eps -- can entail "unique attractor" or "no nontrivial
  cycles": T_minus satisfies BX(eps, K) for every unit eps and has
  three disjoint attractors, each with an x^(1/4)-floored basin.
  [map: class-A (2,3) parity systems in shortcut normalization;
  genuine T and T_minus in shortcut form as in L96]
status: proved
tier: 0
lean: Collatz.L97.claim
depends_on: [L96, L32, L33, L34]
created: 2026-07-23T21:05:00Z
updated: 2026-11-27T16:34:15Z
---

# theory/g2_divergence/bx/L97_backward_tree_floor

[[theory/g2_divergence/bx/_index|..]]

[[theory/g2_divergence/bx/L97_backward_tree_floor/_proof|_proof]]: Proof of L97 (backward tree floor): the mod-9 steering tables,
the one-branching-move lemma (steering radius 3), disjointness of
subtrees at non-periodic points, the derived binary tree with its
four invariants, the 2^d count giving the x^(1/4) floor, the four
root applications, and the eps-uniformity no-go.

[[theory/g2_divergence/bx/L97_backward_tree_floor/evidence/_index|evidence/]]: Machine evidence for L97: the mod-9 steering tables entry by
entry (both signs, worst distance exactly 3), the four root
certificates, the derived binary tree of the proof built exactly
to depth 12 with all invariants checked, and the x^(1/4) floor
verified by exact integer comparison on exactly computed ancestor
sets of all four roots.

***

**Significance.** This is the engine of the backward package: the
soundness direction of the backward-counting method at its coarsest
level. [[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]] supplies
the inputs -- the E and O maps, label transport with level drop, and the
size windows -- and this claim converts them, by one worst-case steering
path through the mod-9 doubling 6-cycle, into an unconditional
x^(1/4) floor on every backward tree rooted at a non-periodic
unit-label point. The floor is real mathematics bought by the extension
axioms: nothing of this shape is available from Ax1-Ax3 alone (L96's
Lemma C and Proposition S*). At the same time, part (iv) is the area's
KL-grade no-go, upgrading
[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]](c) from
bare counting to the full backward grade: the engine measures every
T_minus attractor exactly as even-handedly as genuine T's, so the
extended axiom set still cannot force a unique attractor.

**How the engine works.** Labels mod 9 restricted to units form a
single doubling 6-cycle [1, 2, 4, 8, 7, 5]; for each sign, exactly two
unit classes are live-branching (odd child again unit-label): L(+1) =
{2, 8}, L(-1) = {1, 7}. From any unit class, at most 3 doublings reach
the live set. So from any non-periodic unit-label vertex one can steer
along the E-ray for j <= 3 steps and then split into TWO unit-label,
non-periodic children (the even child and the live odd child) at
s~-cost at most 16 = 2^(3+1) per split; non-periodicity of the root
makes the two subtrees disjoint, so d rounds yield a full binary tree
of 2^d distinct ancestors within s~ <= 16^d s~(u0) -- which is the
gamma = log 2 / log 16 = 1/4 floor.

**How to verify.** [_proof.md](_proof.md) is the complete argument
(steering tables, the four induction invariants, the count, the
applications, the no-go). `evidence/main.py` checks the mod-9 tables
entry by entry, the root certificates (off-cycle, unit-label, one step
into each attractor), builds the derived binary tree constructively to
depth 12 for all four roots verifying every invariant exactly, and
confirms the floor by exact integer comparison against exactly computed
ancestor sets.

**Honesty.** An x^(1/4) floor is a counting statement: it says nothing about
positive density of any basin, and is consistent with all of Ax1-Ax3. Nothing
here concerns the genuine bad set B: the T_minus floors are basin-count floors
for a model with three attractors, showing the axioms measure every attractor
even-handedly. The no-go (iv) is sharp in a stronger, single-member form: the
two-track witness (claim id L99) carries the full package at every level with
two disjoint attractors, each ancestry x^(1/4)-floored by this engine, and a bad
set of proved positive lower density -- so the second-attractor question in
exceptional-set form fails to exclude at this grade, and its literal-basin form
is exactly the routing question (claim id L101), not anything this engine
decides. Both root hypotheses do real work: at a periodic root the two subtrees
need not be disjoint (backward paths can wrap the cycle), and a zero-label root
can have a logarithmically thin bare E-ray as its entire ancestry -- the exact
zero-label dichotomy, and what it costs a divergent orbit, is
[[theory/g2_divergence/bx/L98_bx2_ancestry_structure/_index|L98]], which consumes this
engine as its unit branch. gamma = 1/4 is the honest exponent of THIS
derivation, not the method's optimum: the classical deep-level optimized
exponent (0.84) is cited as benchmark only and never used, and the in-class
sharpening program lives on the open door
[[research/g2_divergence/bx/backward_tree_floor_l97/doors/level2_phase_average/_index|level2_phase_average]].

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L97 as the backward-explosion package's first purchase: the certified
x^(1/4) tree floor the BX axioms buy]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). Statement cross-checked
against the registry-of-record row; dependencies recorded as L96 (the
package),
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] (the class-A
interface) and L33 (T_minus membership
constants and its three cycles), the latter two consumed by the
applications in (iii), and
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]], which the
Lean proof reaches through L96. Author-recorded (tier 0): the retained
evidence is the proof, the primary harness, and the reviewer's
harness under
[[theory/g2_divergence/bx/L97_backward_tree_floor/evidence/verify/_index|evidence/verify/]]
-- a leg, not a report. The declaration named in the `lean:` field,
`Collatz.L97.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); its proof
uses the Lean modules of
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]],
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]],
[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]] and
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, and the tier stays as recorded. This card describes a fresh-context
refutation review -- the filed statement confirmed a faithful precise
expansion of the row (the engine floor, the axiom subset, gamma = 1/4
from the mod-9 doubling 6-cycle at worst steering distance 3, the
four application constants s~ = 10/4/16/52 with roots one step into
their attractors, and the eps-uniform no-go), both steering tables
rebuilt by hand with Step 0's closure, Step 2's disjointness
contradiction, the four tree invariants, and Step 4's floor
arithmetic including the x = s~(u0) boundary all verified, both
evidence modes green, and two original attacks (a root sweep over ALL
144 unit-label off-cycle roots u0 <= 120 -- the theorem quantifies
over every non-periodic unit-label root where the shipped evidence
tests four -- with the floor checked at every integer x in [s~, 6000]
by exact integers on independently computed ancestor sets, zero
kills; and the derived tree rebuilt to depth 14, beyond the
evidence's 12, both signs) -- that failed to refute the claim. The
review's one robustness finding is folded in: the evidence's
two steered-walk loops carry a doubling cap, converting
hang-class corruptions (a sign-flipped odd child; a 3-divisible
root label) into fast red failures. The two attacks
are preserved as the second-route check under `evidence/verify/`; no
record of the review itself (revision, scope, verdict, grade) is
retained, so it confers no tier.

## Roadmap

The delivered floor and the described scrutiny are folded into the
standing prose. The verification record and the door:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader, with the
  premises L96, L32 and L33 reading tier at least 1 at filing (L96
  reads tier 0 in the ledger; L32 and L33 read tier 1). The review
  described in
  Standing has none; the retained reviewer harness under
  `evidence/verify/` is a leg, not a report.
- [ ] The exponent-sharpening program -- the open
  [[research/g2_divergence/bx/backward_tree_floor_l97/doors/level2_phase_average/_index|level2_phase_average]]
  door, whose first rungs are realized as L95, L103, and
  [[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130]].

**Next:**

1. Quantify the deep-level limit of the certified class-wide exponent
   with C1-windows (how much of the classical 0.84 is available in
   class generality) -- the door's remaining open half.
2. Axiomatize the windowed format's additive-constant advantage
   cleanly at the package level -- the door's other named remainder;
   the door turns load-bearing only when a consumer trades on the
   exponent.

## Research

Approaches and exploratory work concerning L97 are collected in
[[research/g2_divergence/bx/backward_tree_floor_l97/_index|its research collection]].
