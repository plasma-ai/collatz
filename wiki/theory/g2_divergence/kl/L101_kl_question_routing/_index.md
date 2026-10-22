---
name: theory/g2_divergence/kl/L101_kl_question_routing
desc: |
  L101 (Q(KL) routing): the second-attractor question Q(KL) split
  and treated. Exceptional-set form ANSWERED (fails to exclude) by
  the instance S_W; literal basin form reduced (iff) to the routing
  problem R(K), whose design space is bounded by Lemma F (one free
  label trit per off-cycle odd backward step) and the Ray-Pattern
  Lemma (live-live-dead forced per E-ray at K >= 2). The all-live
  theta = 1 design is unreachable at K >= 2, consistent at K = 1.
  Proved.
tags: []
sources: []
id: L101
statement: |
  Class A, the backward package BX(eps, K), maps E/O, labels
  lambda_k, Lemmas A/B/G, and the system (D1)-(D3) are those of
  L96; the engine floor is that of L97; the witness S_W with its
  transported labels is that of L49 and L99; KL-Count is that of
  L100. Q(KL): is there a class-A member S satisfying Ax1-Ax3 and
  BX(eps, infinity) with two disjoint periodic orbits P1, P2 whose
  basins satisfy (1) dbar(B2) > 0 in the s-counting and (2) P1 has
  an off-cycle unit-label entry point (so B1 carries the x^(1/4)
  engine floor)? (a) EXCEPTIONAL-SET FORM: ANSWERED (fails to
  exclude), by instance -- S_W carries full BX at every level and
  unit eps with uniform O(1) itinerary discrepancy, two disjoint
  attractors P1 = {1, 2}, P2 = {5, 10} each with an off-cycle
  unit-label entry point and hence an x^(1/4)-floored ancestry, and
  a model-internal bad set of lower density >= 1/5; so KL-grade
  backward counting at ANY label depth, even joined with the
  uniform floors of L100, fails to exclude a second attractor
  coexisting with the first attractor's polynomial floor and a
  positive-density exceptional set. (b) LITERAL BASIN FORM: reduced
  (iff, level by level) to the routing problem R(K) -- does a
  class-A member with BX(eps, K) contain disjoint cycles P1, P2
  with (R-a) an off-cycle non-periodic unit-label entry point into
  P1 and (R-b) Anc(P2) (= the basin of P2) of positive upper
  s-density? -- with the design space bounded by two theorems.
  LEMMA F (finite-level freedom): for finite K >= 2 and x
  NON-PERIODIC with odd preimage O(x), the axioms pin
  lambda_(K-1)(O(x)) (Lemma A) and ALL THREE coherent lifts to
  Z/3^K are BX0-BX3-consistent AT THE STEP (x, O(x)) -- exactly one
  free label trit per off-cycle odd backward step. The freedom is
  design-space freedom (a member may be built either way), not
  relabeling freedom in a fixed member: in a fixed member,
  constraints at OTHER steps can pin the lift, and the free trit
  survives relabeling exactly on dead (zero-label) O-children.
  Inductively, the label j odd steps below a root is
  root-determined exactly at level K - j, and O-child liveness is
  root-determined only within K - 2 odd steps.
  The non-periodicity hypothesis is necessary: at cycle points --
  in the corpus's own compliant witness genuine T, x = 2, O(2) = 1,
  E(1) = 2 = x -- BX2-even at O(x) is a second constraint on
  lambda_K(O(x)) and eliminates two of the three lifts (zero free
  trits). At K = infinity there are no free trits: one root label
  alpha in Z_3 forces every label and every liveness (alpha-rigid).
  RAY-PATTERN LEMMA: at every K >= 2, the O-children along any
  unit-label E-ray are forced to cycle live-live-dead (lambda_1
  values (1, 2, 0) eps in cyclic order); the only per-ray freedom
  is the phase. COROLLARY: the all-live theta = 1 design (counting
  ansatz 4^theta - 3^theta = 1, unique positive root theta = 1) is
  UNREACHABLE at K >= 2 but label-law consistent at K = 1 (full
  level-1 realizability open) -- a strict K = 1 vs K >= 2
  separation. HARDNESS MARKER (statement-level, no theorem
  content): R(infinity) decides exponent-1 growth for alpha-forced
  forests. [map: class-A members + S_W (shortcut-form kit)]
status: proved
tier: 0
depends_on: [L49, L96, L97, L99, L100]
created: 2026-07-23T21:20:00Z
updated: 2026-10-18T10:04:43Z
---

# theory/g2_divergence/kl/L101_kl_question_routing

[[theory/g2_divergence/kl/_index|..]]

[[theory/g2_divergence/kl/L101_kl_question_routing/_proof|_proof]]: Proof of L101: part (a) as a conjunction of L99's compliance and
floors with L49's bad-set density; the iff-reduction of the
literal basin form to R(K); Lemma F with the necessity
counterexample at cycle points and the K = infinity alpha-rigidity
contrast; the Ray-Pattern Lemma by the mod-9 doubling cycle and
Lemma-A steering; the theta = 1 unreachability and K = 1 freedom
corollaries; the R(infinity) hardness remark.

[[theory/g2_divergence/kl/L101_kl_question_routing/evidence/_index|evidence/]]: Machine evidence for L101: exact-integer verification of the
Lemma-F three-lift structure (full enumeration, K = 2..6), the
cycle-point necessity counterexamples, the two Ray-Pattern
3-cycles and the live-live-dead pattern on concrete genuine-T
rays, bare zero-label rays, the theta = 1 identity facts, the
K = 1 freedom enumeration, and cycle pinning on genuine {1, 2}.

***

**Significance.** Q(KL) asks whether a class-A member can carry a
floored first attractor, a positive-density second basin, and full
backward-counting structure together. This claim proves the exceptional-set
instance and the iff reduction of the literal question to R(K). Its Lemma F
and Ray-Pattern Lemma describe the permitted labels and the forced
live-live-dead pattern; the all-live idealization is forbidden from level 2.

The literal existence question is answered separately by
[[theory/g2_divergence/kl/L716_sw_positive_density_second_basin/_index|L716]],
an author-recorded corollary consuming Mazur's L715 counting bound. The existing
S_W witness has planted basin 5R, where R is the genuine reaching-1 set,
and hence lower s-density at least c/5. That new consequence does not change
this claim's precise statement, dependencies, or standing. Its structural
lemmas and routing reduction remain the established results recorded here;
the stronger all-live and quantitative exponent questions remain separate.

**Statement repair carried (Lemma F hypothesis).** Lemma F as first
recorded quantified over ALL x with an odd preimage and is FALSE at cycle
points: at genuine T's x = 2 (O(2) = 1, E(1) = 2 = x) the E-ray of O(x)
wraps back into x, BX2-even becomes a second constraint on
lambda_K(O(x)), and at K = 2 it eliminates two of the three lifts
(machine-checked in `evidence/main.py`; same failure at the T_minus fixed
point and, by conjugacy, at S_W's cycles). The lemma here carries the
repairing hypothesis "x non-periodic (O(x) off-cycle)", matching the
qualifiers on the engine and its ancestry-structure siblings; the
free-trit clause of the statement is scoped to off-cycle steps the same
way. Downstream consumption is unaffected: every use in this suite is of
the rigidity/upper-bound direction, which only gains from extra
constraints at cycle steps.

**Honesty: what is and is not claimed.**

- Part (a) is a theorem, an exact conjunction of L99(i)+(ii) with
  L49(a). Its proof establishes positive bad-set density from track
  invariance without any convergence-density input. It does not itself
  prove positive density of the planted basin.
- In S_W, basin({5,10}) is 5 times the genuine reaching-1 set. The
  additional density bound is recorded in
  [[theory/g2_divergence/kl/L716_sw_positive_density_second_basin/_index|L716]]
  at tier 0, using L715. The standing recorded on this page covers its
  original statement and proof, not that added consequence.
- The reduction, Lemma F, the Ray-Pattern Lemma, and both corollaries are
  theorems. The hardness marker (R(infinity) decides exponent-1 for
  alpha-forced forests) is a statement-level remark with NO theorem
  content: at K = infinity the forest shape is alpha-forced but sizes
  compound through Ax2 windows that are not uniformly bounded along paths
  through small sizes, so no bounded-factor equivalence between shape
  growth and counting is claimed.
- No exponent value for the FORCED (live-live-dead) pattern is asserted
  anywhere: scalar renewal computations are invalid for it (O-children
  can sit below their parents in size), and the honest tool -- the
  level-2 phase-matrix Perron certificate -- is an open door, not a
  result.
- Nothing here claims anything about genuine-map basins or the genuine
  bad set.

**How to verify.** [_proof.md](_proof.md) carries the complete argument:
part (a) by citation-and-conjunction, the R(K) reduction in both
directions, Lemma F's inspection proof plus the necessity counterexample,
the Ray-Pattern computation (2 a primitive root mod 9; the (2, 8, 5) and
(1, 2, 0) 3-cycles), the corollaries, and the hardness remark.
`evidence/main.py` re-verifies every finite leg in exact integers: the
three-lift structure with full enumeration at small K, both cycle-point
counterexamples, both 3-cycles, the live-live-dead pattern on concrete
genuine-T rays, the K = 1 freedom, and the theta = 1 identity facts.

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter]] places
the KL routing equivalence and structural lemmas beside the other model
obstructions. The literal existence consequence belongs to L716.

**Standing.** Proved (see [_proof.md](_proof.md)); machine evidence green in
quick and full modes. Author-recorded (tier 0): the retained verification
evidence is the reviewer harness under `evidence/verify/`, a leg without a
report or grade. This card describes a fresh-context refutation review --
with the declared Lemma-F repair scrutinized hardest -- that confirmed the
repair complete and faithful (the corrigendum content carried in full, the
non-periodicity hypothesis genuinely load-bearing, the necessity
counterexamples machine-checked including the by-conjugacy S_W cycle
assertion the evidence skips); matched the filed statement to the row of
record; re-derived the proof in full (reduction both directions, Lemma-F
local consistency, the induction bookkeeping, Ray-Pattern via the mod-9
doubling cycle, the theta = 1 ansatz algebra, K = 1 freedom); confirmed
both evidence modes green with three mutation probes convicting red and
fast; and mounted original attacks (the fixed-member lift-extension probe
that grounded the statement's scope sentence, Ray-Pattern on S_W both
tracks, planted-cycle necessity, K = 7, 8 enumeration) that failed to
refute the claim; no report, grade or verdict of that review naming its
subject revision is retained in this repository. The review's three
precision findings are folded in (the Lemma-F scope sentence in the
statement and _proof.md, the stale L99 part numbering here and in L99's
significance prose, and an F/G track swap in one _proof.md sentence); its
harness is retained verbatim under
[[theory/g2_divergence/kl/L101_kl_question_routing/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier. Every
lemma was re-derived for this page and the machine legs re-implemented
fresh. Consumes
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]]
(package, Lemmas A/B/G),
[[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]] (engine floor,
via L99),
[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]] (witness
construction and bad-set density),
[[theory/g2_divergence/kl/L99_sw_full_package/_index|L99]] (S_W compliance, floors, labels),
and [[theory/g2_divergence/kl/L100_kl_count_interlock/_index|L100]] (the uniform
floors named in part (a)'s consequence). The zero-label bare-ray fact is
re-proved inline (one line from BX2-even + BX3), so the ancestry-structure
claim historically cited for it is not a dependency.

## Roadmap

- [x] Literal R(K) for every finite K >= 2 and at infinity: the existing
  S_W witness meets both basin conditions by
  [[theory/g2_divergence/kl/L716_sw_positive_density_second_basin/_index|L716]],
  at author-recorded standing under its L715 premise.
- [ ] Full class-A realization of the all-live level-1 forest. L716's
  live-live-dead witness does not realize that stronger prescribed shape.
- [ ]
  [[research/g2_divergence/kl/kl_question_routing_l101/doors/level2_perron_certificate/_index|level2_perron_certificate]]
  -- an explicit matrix and rational certificate quantifying the forced
  pattern and improving L97's engine floor. Positive-density
  existence does not depend on this certificate.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of
  an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The retained
  reviewer harness there is a leg, not a report; the review described in
  Standing left none.

The
[[research/g2_divergence/kl/kl_question_routing_l101/doors/routing_problem_rk/_index|routing page records the structural constraints and the supplied witness]].

## Research

Approaches and exploratory work concerning L101 are collected in
[[research/g2_divergence/kl/kl_question_routing_l101/_index|its research collection]].
