---
name: theory/g2_divergence/bx/L98_bx2_ancestry_structure
desc: |
  L98 (BX2 ancestry structure): in class-A members with the level-2
  backward package BX(eps, 2), ancestry is dichotomous -- a
  zero-label point's backward tree is exactly its even ray
  (log-thin, count bound valid for x >= s(u)), a non-periodic
  unit-label point's is x^(1/4)-thick. Divergence forces infinitely
  many odd steps (Ax2 alone), so a divergent set is empty or
  polynomially thick: the log-thin ghost shape, satisfiable under
  Ax1-Ax3, dies under BX. Proved; map: class-A shortcut systems.
tags: []
sources:
  - https://arxiv.org/pdf/math/0309224
id: L98
statement: |
  Let S = (X, T, s, pi) be a (2,3) parity system (class A in the
  sense of L32, constants (C0, C1, C2)) satisfying BX(eps, 2) --
  the backward package of L96 at levels 1 and 2. Write
  s~ := s + 2 C1 and Anc(u) := {z : T^m(z) = u for some m >= 0};
  call z divergent if s(T^m(z)) -> infinity as m -> infinity.
  (i) (Ancestry dichotomy.) For every u in X: if lambda_1(u) = 0
  in Z/3, then Anc(u) = {E^j(u) : j >= 0} exactly -- the bare even
  ray -- and, when s(u) > 2 C1,
  #{z in Anc(u) : s(z) <= x} <= log2(x / (s(u) - 2 C1)) + 1 for
  all x >= s(u); if lambda_1(u) != 0 in Z/3 and u is non-periodic,
  then #{z in Anc(u) : s(z) <= x} >= (1/2)(x / s~(u))^(1/4) for
  all x >= s~(u). (Unit-label periodic u is covered by neither
  branch.) (ii) (Divergence forces odd steps; Ax2 only.) Every
  divergent orbit has infinitely many times m with
  pi(T^m(z)) = 1. (iii) (Thick divergence.) If S has a divergent
  point g, then with m1 := min{m >= 0 : pi(T^m(g)) = 1} and
  x1 := T^(m1+1)(g), the divergent set
  D(S) := {z in X : z divergent} satisfies
  #{z in D(S) : s(z) <= x} >= (1/2)(x / s~(x1))^(1/4) for all
  x >= s~(x1): divergence is absent or polynomially thick, and a
  log-thin divergent set (O(log x) points of size <= x) is
  impossible. (iv) (The boundary, exactly.) For a class-A member
  let P' be the property: there is a nonempty, T-invariant,
  backward-closed (T^{-1}(A) subset A) set A of divergent points
  with #{z in A : s(z) <= x} = O(log x). Then P' is satisfiable
  under Ax1-Ax3 -- the ghost-ray member S* of L34 satisfies P' via
  A = G, the ghost set -- and unsatisfiable under
  Ax1-Ax3 + BX(eps, 2): no BX-compliant member has such a set. The
  separating input is backward even-completeness plus label
  transport, not counting statistics: part (i) uses neither Ax1
  nor Ax3. The S* leg concerns the invariant ghost set G only, not
  the full divergent set D(S*), whose N-part is the genuine map;
  no claim about the genuine map's divergent set is made. [map:
  class-A (2,3) parity systems in shortcut normalization; the S*
  leg's N-part is the genuine shortcut map T(n) = n/2 (n even),
  (3n+1)/2 (n odd)]
status: proved
tier: 0
depends_on: [L96, L97, L34, L32]
created: 2026-07-23T21:30:00Z
updated: 2026-10-07T22:42:01Z
---

# theory/g2_divergence/bx/L98_bx2_ancestry_structure

[[theory/g2_divergence/bx/_index|..]]

[[theory/g2_divergence/bx/L98_bx2_ancestry_structure/_proof|_proof]]: Proof of L98 (BX2 ancestry structure): the zero-branch induction
from BX2/BX3 with the size-window count (repaired range
hypothesis derived, not assumed), the unit branch via the L97
engine, the Ax2-only odd-steps lemma, the reduction of thick
divergence to the engine at the first post-odd point, and both
legs of the P'-separation with the exact axiom usage read off.

[[theory/g2_divergence/bx/L98_bx2_ancestry_structure/evidence/_index|evidence/]]: Machine evidence for L98: the dichotomy preimage laws exhaustive
on genuine T and T_minus, ray exactness by forward iteration at
zero-label roots, the repaired count bound on a sweep of
zero-label roots with the small-x witness showing the range
hypothesis is load-bearing, the Ax2 even-tail contraction, the
odd-step landing law, and the ghost-set facts of the
satisfiability leg.

***

**Significance.** This claim is what the backward package does to
divergent witnesses: it converts the engine floor of
[[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]] into a
structure theorem on ancestry and a hard boundary for the ghost-ray
shape. In any member carrying BX(eps, 2) (the package of
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]]), every point's
backward tree is one of exactly two things: the bare even ray
(zero-label points -- logarithmically thin), or an x^(1/4)-thick forest
(non-periodic unit-label points). Divergence, if a member has it at
all, must therefore arrive polynomially thick (iii): the log-thin
divergent shape of the ghost-ray witness
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] -- which is
satisfiable under Ax1-Ax3 alone -- is unsatisfiable once BX(eps, 2) is
added (iv). This is the exact separation P' between the forward
statistical axioms and the backward package, and the boundary is
structural (backward completeness plus labels), not statistical.

**The exclusion in context.** The ghost shape dies three independent
ways, each naming a different non-statistical input: 2-adic affine
integrality kills periodic-itinerary divergence of any thickness
([[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35]]);
BX1 alone kills the literal S* (ghosts lack even preimages --
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]], Proposition
S*); and part (iii) here kills any log-thin divergent set in any
BX(eps, 2) member. The third is the strongest: it holds class-wide,
not only for arithmetic members, so it constrains every future
ghost-style witness -- any divergence a BX-compliant witness plants
must arrive with an x^(1/4)-thick ancestry attached.

**Statement precision.** The zero-branch count bound carries two
hypotheses that do real work. The range x >= s(u) is load-bearing: for
x below s(u) the ray has no points of size <= x while the right side
can be negative (genuine T at u = 6, x = 1: zero ancestors against a
bound of -1), so the bound without the range is false; nothing
downstream consumes small x -- part (iv) uses only large-x
log-thinness. The floor s(u) > 2 C1 makes the denominator positive;
the ray equality Anc(u) = {E^j(u)} needs neither hypothesis. On the
unit side, non-periodicity is required exactly as in
[[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]]: unit-label
periodic points are covered by neither branch of the dichotomy.

**How to verify.** [_proof.md](_proof.md) is the complete argument: the
zero-branch induction from BX2/BX3, the count from the size windows,
the Ax2-only odd-steps lemma, the reduction of (iii) to the engine at
the first post-odd point, and both legs of the separation (iv).
`evidence/main.py` checks the dichotomy laws exhaustively on genuine T
and T_minus, the exact ray equality and the repaired count bound on a
sweep of zero-label roots, the small-x witness showing the range
hypothesis is load-bearing, the even-tail contraction behind (ii), the
unit-label landing law behind (iii), and the ghost-set properties
consumed by (iv)'s satisfiability leg.

**Honesty.** Part (iii) does NOT exclude divergence in BX-compliant members: an
x^(1/4)-thick divergent set has density 0 and is consistent with Ax1-Ax3.
Whether any class-A member with BX(eps, infinity) has a divergent point is open
in both directions -- the repair program and its closure tool live on the open
door
[[research/g2_divergence/bx/bx2_ancestry_structure_l98/doors/ghost_forest_repair/_index|ghost_forest_repair]].
The zero-label branch shows the axioms permit thin ancestry at zero-label
points; it does not exhibit a member realizing a zero-label divergent point. And
nothing here says anything about the genuine bad set B: for the genuine map the
unit branch merely re-proves a weak classical-shaped floor; the content of this
page is the class-level separation (iv), a statement about proofs and models,
not about B.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L98 as the ancestry dichotomy of its backward-explosion package: what
BX forces about every point's backward forest, and what it still
cannot force about attractors]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). Statement cross-checked
against the registry-of-record row, whose repaired zero-branch range
hypothesis (x >= s(u)) this page carries. Dependencies:
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]] (the package,
Lemmas B and S, Proposition S*),
[[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]] (the unit
branch of (i) is its engine floor verbatim),
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] (the S*
witness and its ghost-set facts for (iv)'s satisfiability leg), and
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] (the class-A
interface and Ax2, the only forward axiom consumed). Author-recorded
(tier 0): the retained evidence is the proof, the primary harness,
and the reviewer's harness under
[[theory/g2_divergence/bx/L98_bx2_ancestry_structure/evidence/verify/_index|evidence/verify/]]
-- a leg, not a report. This card describes a fresh-context
refutation review -- the filed statement matched to the row including
the declared D27 x-range repair and the constructive x1 form of the
corollary, all four proof parts re-derived by hand (the zero-branch
ray equality by BX-transport induction, the count with the
ray-empty-below-s(u) subderivation this page proves outright, the
Ax2-only even-tail contraction, and both (iv) legs) with the
dependency graph confirmed acyclic, both evidence modes green
including the genuine negative control (the pre-repair inequality
must fail and does) with two mutation probes convicting fast and no
hang class, and an original attack (the zero-branch count bound on a
PERTURBED gauge s(n) = n + (n mod 7) with C1 = 16, exercised at 1347
tight cells including x = s(u), where a denominator error in s~ would
die; T_minus ray exactness by forward classification at four roots,
which the primary evidence checks for genuine T only; and a
unit-label periodic fence probe at T_minus u = 1 confirming the label
hypothesis is load-bearing and the fence honest) -- that failed to
refute the claim. The review's harness is preserved as the
second-route check under `evidence/verify/`; no record of the review
itself (revision, scope, verdict, grade) is retained, so it confers no
tier.

## Roadmap

The delivered dichotomy and the described scrutiny are folded into the
standing prose. The verification record and the door:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader, with the
  premises L96, L97, L34 and L32 reading tier at least 1 at filing
  (on 2026-10-07 the ledger reads L32 and L34 at tier 1, L96 and L97
  at tier 0). The review described in Standing has none; the retained
  reviewer harness under `evidence/verify/` is a leg, not a report.
- [ ] Whether any class-A member with BX(eps, infinity) has a divergent point
  (open in both directions) -- the
  [[research/g2_divergence/bx/bx2_ancestry_structure_l98/doors/ghost_forest_repair/_index|ghost_forest_repair]]
  door.

**Next:**

1. Push a level-k WORST-phase Perron lower bound past 1/2, uniform in
   the root label -- the door's quantified closure tool; the
   phase-average engines are its first rungs, and clearing 1/2 closes
   the repair question negatively.
2. Or attempt the positive construction: a divergent ray with a
   label-compatible backward forest of growth exponent in (7/16, 1/2]
   (at least 1/4 by this claim alone; above 7/16 under BX(eps, 3) by
   [[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130]],
   proved, tier 0), verified as a class-A member.

## Research

Approaches and exploratory work concerning L98 are collected in
[[research/g2_divergence/bx/bx2_ancestry_structure_l98/_index|its research collection]].
