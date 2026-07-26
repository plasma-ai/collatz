---
name: g2_divergence/kl/L101_kl_question_routing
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
tier: 1
depends_on: [L49, L96, L97, L99, L100]
created: 2026-07-23T21:20:00Z
updated: 2026-07-23T21:17:35Z
---

# g2_divergence/kl/L101_kl_question_routing

[[g2_divergence/kl/_index|..]]

[[g2_divergence/kl/L101_kl_question_routing/_proof|_proof]]: Proof of L101: part
(a) as a conjunction of L99's compliance and floors with L49's bad-set density;
the iff-reduction of the literal basin form to R(K); Lemma F with the necessity
counterexample at cycle points and the K = infinity alpha-rigidity contrast; the
Ray-Pattern Lemma by the mod-9 doubling cycle and Lemma-A steering; the
theta = 1 unreachability and K = 1 freedom corollaries; the R(infinity) hardness
remark.

[[g2_divergence/kl/L101_kl_question_routing/doors/_index|doors/]]: Doors of
L101: the open routing problem R(K) itself (the word-balance and density core at
finite K >= 2, plus the exponent-1 question R(infinity)) and the level-2
phase-matrix Perron certificate whose root is both the honest class exponent for
the forced ray pattern and the feasibility boundary for R(2).

[[g2_divergence/kl/L101_kl_question_routing/evidence/_index|evidence/]]: Machine
evidence for L101: exact-integer verification of the Lemma-F three-lift
structure (full enumeration, K = 2..6), the cycle-point necessity
counterexamples, the two Ray-Pattern 3-cycles and the live-live-dead pattern on
concrete genuine-T rays, bare zero-label rays, the theta = 1 identity facts, the
K = 1 freedom enumeration, and cycle pinning on genuine {1, 2}.

***

**Significance.** Q(KL) is the second-attractor question for KL-grade
backward counting: can a class-A member carry a floored first attractor, a
positive-density second basin, and full backward-counting structure all at
once? This page answers the half that matters for the no-go atlas and
names the half that stays open. The exceptional-set reading -- where the
second-basin demand is weakened to a positive-density exceptional set --
is settled by the witness of
[[g2_divergence/kl/L99_sw_full_package/_index|L99]]: backward-counting
structure at any depth, even with the uniform floors of
[[g2_divergence/kl/L100_kl_count_interlock/_index|L100]] on top, cannot
exclude the configuration. The literal reading is NOT settled; its exact
remainder is the routing problem R(K), and the two lemmas proved here --
Lemma F and the Ray-Pattern Lemma -- are the fence around R(K)'s design
space: backward-forest SHAPE is axiom-forced, labels carry exactly one
free trit per off-cycle odd step (none at K = infinity), and every
unit-label E-ray must run its O-children live-live-dead. The corollary
kills a natural idealization: the all-live design whose counting ansatz
sits exactly at exponent 1 is forbidden from level 2 on, so any
real level->=2 forest is strictly sparser, ray by ray, than the theta = 1
profile.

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

- Part (a) is a theorem, an exact conjunction of L99 (i)+(ii) with
  L49 (a). Its second requirement is met with BAD-SET density in place of
  second-BASIN density: the exceptional mass is provably fat, but how it
  splits between "converges to P2" and "does neither" is not controlled.
  That is exactly why the literal form stays open.
- In S_W, basin({5, 10}) is 5 x {n : the genuine T0-orbit of n reaches
  1}: its density is the genuine convergence-density question transported
  to the F-track. Nothing is claimed about it, in either direction.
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

**Area frame.** [[g2_divergence/_index|The g2_divergence chapter frames
L101 as the routing theorem of its KL lane: the basin-density question
reduced level-by-level to the word-balance problem R(K), with the
exponent-1 wall located]].

**Standing.** Proved (see [_proof.md](_proof.md)); machine evidence green in
quick and full modes. The claim holds at tier 1: an independent
fresh-context refutation campaign -- with the declared Lemma-F repair
scrutinized hardest -- confirmed the repair complete and faithful (the
corrigendum content carried in full, the non-periodicity hypothesis
genuinely load-bearing, the necessity counterexamples machine-checked
including the by-conjugacy S_W cycle assertion the evidence skips);
matched the filed statement to the row of record; re-derived the proof in
full (reduction both directions, Lemma-F local consistency, the
induction bookkeeping, Ray-Pattern via the mod-9 doubling cycle, the
theta = 1 ansatz algebra, K = 1 freedom); confirmed both evidence modes
green with three mutation probes convicting red and fast; and mounted
original attacks (the fixed-member lift-extension probe that grounded
the statement's scope sentence, Ray-Pattern on S_W both tracks,
planted-cycle necessity, K = 7, 8 enumeration) that failed to refute
the claim.
The campaign's three precision findings are folded at source (the
Lemma-F scope sentence in the statement and _proof.md, the stale L99 part
numbering here and in L99's significance prose, and an F/G track swap in
one _proof.md sentence); its harness is preserved verbatim as
[[g2_divergence/kl/L101_kl_question_routing/evidence/verify/_index|verify]]
evidence. Every lemma was re-derived
for this page and the machine legs re-implemented fresh. Consumes
[[g2_divergence/bx/L96_backward_package_bx/_index|L96]]
(package, Lemmas A/B/G),
[[g2_divergence/bx/L97_backward_tree_floor/_index|L97]] (engine floor,
via L99),
[[g2_divergence/b2/L49_two_track_witness/_index|L49]] (witness
construction and bad-set density), L99 (S_W compliance, floors, labels),
and [[g2_divergence/kl/L100_kl_count_interlock/_index|L100]] (the uniform
floors named in part (a)'s consequence). The zero-label bare-ray fact is
re-proved inline (one line from BX2-even + BX3), so the ancestry-structure
claim historically cited for it is not a dependency.

## Roadmap

- [ ]
  [[g2_divergence/kl/L101_kl_question_routing/doors/routing_problem_rk/_index|routing_problem_rk]]
  -- R(K) itself: the word-balance and density core at finite K >= 2, the
  exponent-1 question R(infinity), and the open full level-1 realizability.
- [ ]
  [[g2_divergence/kl/L101_kl_question_routing/doors/level2_perron_certificate/_index|level2_perron_certificate]]
  -- the honest exponent tool for the forced live-live-dead pattern (scalar
  renewal computations are invalid for it).

**Next:**

1. level2_perron_certificate -- one certificate (integer u, rational rho,
   M u >= rho u) lands both the honest class exponent for the forced
   pattern and the feasibility boundary for R(2)'s density demand; the
   engine half (lifting the class exponent above 1/4) targets L97.
2. routing_problem_rk at the smallest hard level, K = 2 -- either
   resolution is a boundary lemma for the witness program, and the fence
   (Lemma F's off-cycle trits, live-live-dead rays) already bounds the
   design space.
