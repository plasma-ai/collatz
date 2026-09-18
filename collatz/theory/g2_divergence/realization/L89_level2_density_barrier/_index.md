---
name: theory/g2_divergence/realization/L89_level2_density_barrier
desc: |
  L89 (level-2 density barrier): steering rigidity (level-2 models
  steer lifts, never prune -- pruned subtrees like the windowed W_h
  are non-models), the explicit stationary witness M* (schedule
  sigma* = {1->4, 4->0, 7->2}, root size 907, exact Perron
  certificate rho <= 191/250), and the barrier 283/1000 <= gamma*_2
  <= log2(191/125) < 0.6118: level-2 congruence counting cannot
  certify positive density. Both signs via L16 certificate transfer.
  Proved; map: T_eps (3n+-1) shortcut.
tags: []
sources: []
id: L89
statement: |
  Work at level k = 2 (classes Z/9) in the level systems of the
  congruence-counting class (L15) over the shortcut maps
  T_eps(n) = n/2 (n even), (3n + eps)/2 (n odd). (a) Steering
  rigidity: in every level-2 element model every available element
  (class == 2 eps mod 3) has an odd child, and the child's residue
  mod 3 is determined by the parent's class alone (the three
  admissible lifts share it); model freedom over the forced
  branching skeleton is exactly the choice of lift mod 9 per odd
  edge plus size slack within the shift-form size laws, never
  pruning. Subtrees of the true backward tree that drop odd children
  of available elements -- in particular the windowed full-window
  subtrees W_h (L87) -- are not models of the class, and
  certificates do not bind them (drop witness: 512 is available in
  the h = 1 full-window subtree with true odd child 341, the fourth
  odd child of 1, outside the window). (b) The steered witness: for
  eps = -1 let sigma* be the stationary schedule {1 -> 4, 4 -> 0,
  7 -> 2} on the available classes mod 9, each value an admissible
  lift, and let M* be the sigma*-unfolding seeded at root class 1
  and root size c = 907 under the exact element-model size laws
  (Definition R1 of L88). Then M* is a level-2 element model of
  axioms (i)-(vii), with exact Perron certificate: a positive
  rational vector v satisfies T v <= (191/250) v entrywise for
  T = (1/2) E + (3/2) O_sigma* on Z/9, and M*'s count satisfies
  N(x) <= x for all x >= 1 (the root size exceeds the certificate's
  cap constant) and N(x) <= C(theta') x^theta' for every
  theta' > theta = 1 + log2(191/250) = log2(191/125), with
  effective C(theta') -- the count bound carries a log factor at
  theta itself; no clean power form at theta is claimed.
  (c) Barrier: 283/1000 <= gamma*_2 <= log2(191/125) < 6118/10000
  (decimal by exact integer powers) -- no derivation sound over
  (i)-(vii) at level 2 certifies positive density, a counting
  exponent above log2(191/125), or co-x^delta completeness.
  (d) Sign symmetry via certificate transfer: the negation
  isomorphism (L16) transports certificates with identical exponent
  data, so a +1 certificate beating log2(191/125) would transport
  to a -1 certificate that M* kills; no plus-side witness is
  constructed (the optimum-to-optimum sweep mirror stands as
  corroboration only). [map: T_eps shortcut, both signs]
status: proved
tier: 0
depends_on: [L15, L16, L88]
created: 2026-07-23T21:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/realization/L89_level2_density_barrier

[[theory/g2_divergence/realization/_index|..]]

[[theory/g2_divergence/realization/L89_level2_density_barrier/_proof|_proof]]: Proof of L89: steering rigidity and the non-model corollary (with
the 512/341 drop witness), the weight argument bounding
composition counts by an exact Perron certificate, the 27-schedule
sweep and the certificate T v <= (191/250) v, modelhood of the
root-size-normalized M* clause by clause, and the barrier and
transfer steps giving 283/1000 <= gamma*_2 <= log2(191/125).

[[theory/g2_divergence/realization/L89_level2_density_barrier/evidence/_index|evidence/]]: Machine evidence for L89: shared-lift steering rigidity (k <= 5,
both signs), the level-2 availability and lift tables, the 512/341
drop witness, the exhaustive 27-schedule sweep both signs with the
sigma* minimizer and its L16 mirror, the entrywise Perron
certificate T v <= (191/250) v, the exact cap-constant comparison
against root size 907, M* fragment laws and honest lower-bound
census, and the bracket decimals by integer powers. Exact
arithmetic; ~0.2 s quick, ~0.3 s full.

***

**Significance.** This is the first level where the realization program
of [[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88]] has
to fight the forced branching of the class. At level 1 the adversary
routes odd mass into the dead class by choice; at k >= 2 the three lifts
of an available class share their residue mod 3, so a model can never
choose deadness -- it can only steer WHERE inside the determined mod-3
fate the odd child lands (part (a), the steering rigidity). The steered
witness M* shows that this remaining freedom still defeats density: one
stationary schedule, chosen by exhaustive sweep of all 27 schedules and
certified by an exact positive-vector Perron bound, produces a genuine
model of the class whose count grows like x^0.612 -- so no level-2
congruence-counting derivation can certify positive density for the true
tree, although the true tree (conjecturally) has it. Together with
[[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]]'s certified
level-2 floor this brackets the level-2 optimum in
[283/1000, log2(191/125)), the first two-sided rung of the exponent
ladder; the level-3 bracket is
[[theory/g2_divergence/realization/L113_level3_density_barrier/_index|L113]]
(the exhaustive 19683-schedule extension of this sweep), and the rising
sequence of certified caps 0, log2(191/125), 1 + log2(863/1000) at
k = 1, 2, 3 is the freedom-stratification datum for the decisive sup
question sup_k gamma*_k = 1.

**The rigidity lesson (what pruned subtrees are not).** Part (a) has a
methodological payload: any construction that keeps only some odd
children of available elements -- however natural -- leaves the class.
The windowed full-window subtree W_h
([[theory/g2_divergence/realization/L87_full_window_subtree/_index|L87]],
the pruned exact subsystem this rigidity excludes from the class) is
the canonical example: it keeps a full finite window of odd children per
unit and drops the rest, and the machine-checked drop witness (512
available, true odd child 341 = the fourth odd child of 1, outside the
h = 1 window) shows W_1 violates the odd-edge totality that certificates
consume. W_h's certified sub-density is therefore CONSISTENT with
certificate soundness -- it escapes the certificate floor precisely by
being outside the class -- and no pruned subtree can serve as a
realization witness. Realization at k >= 2 is lift steering over the
forced skeleton, nothing else.

**Honesty notes.** (1) The count bound at the exponent theta = log2(191/125)
itself carries a log factor; the statement claims the theta'-form for every
theta' > theta, which is all the barrier uses (theta < 1). (2) The clean
certificate constant 191/250 = 0.764 is quoted for auditability; the exhibited
vector certifies a raw ratio near 0.7625, and an independent
characteristic-polynomial bracket places the spectral radius near 0.7621 --
comfortably below the quoted bound. (3) Census semantics: the enumeration census
in the evidence is a LOWER bound on N(y) (a frontier-margin enumeration prunes
paths that peak above the margin before descending), so its N(y) <= y checks are
refutation-probative corroboration only; the theorem rests on the exact Perron
certificate and cap constants, never on the census. (4) The dependence on
[[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88]] (Definition
R1 and Remark R2 are load-bearing in sections 3-4 of the proof) is recorded
explicitly in `depends_on`. (5) M* has not been checked against the enrichment
axiom (viii); the (viii)-enriched level-2 question is open, same status as level
1 -- see
[[research/g2_divergence/realization/level2_density_barrier_l89/doors/enriched_level2_witness/_index|the
enriched-witness door]].

**How to verify.** [_proof.md](_proof.md) is the complete self-contained
argument: steering rigidity and the non-model corollary, the weight
argument bounding composition counts by the Perron certificate, the
27-schedule sweep, modelhood of M* clause by clause (including the
root-size normalization that yields the cap), and the barrier and
transfer steps. `evidence/main.py` machine-checks, in exact
integer/Fraction arithmetic: the shared-lift rigidity at k = 2..5 both
signs, the level-2 availability and lift tables, the drop witness
(including 341's true-tree membership and its position as fourth odd
child of 1), the full 27-schedule sweep both signs with the minimizer
and its mirror, the entrywise certificate T v <= (191/250) v, the exact
cap-constant comparison against the root size 907, the anchor ray, the
R1 laws on an enumerated fragment of M*, the honest lower-bound census,
and the integer-power decimal comparisons for both ends of the bracket.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L89 as the realization program's level-2 barrier: the steered witness
whose certified exponent caps what level-2 congruence data can ever
certify]].

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md),
with every certificate and constant machine-verified exactly. The plus-side
reading rides
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]]'s negation
transport, which carries the certificate to eps = +1 at identical rate. Two
repairs from the claim's original adversarial scrutiny are preserved in the
statement itself: the count bound carries its log factor explicitly (no clean
power form at theta), and the witness is root-size-normalized (root size 907,
exceeding the certificate's cap constant) rather than post-hoc rescaled, keeping
every element-model law exact so that Remark R2 and the windowed lock apply on
the nose. A third repair is inherited by the quoted constant: an earlier coarse
bound (49/64) produced a false first decimal and was re-based to 191/250 with
the exact integer-power decimal 6118/10000. The open directions -- the enriched
witness question and the value-equality question -- live behind
[[research/g2_divergence/realization/level2_density_barrier_l89/doors/enriched_level2_witness/_index|the
enriched-witness door]] and
[[research/g2_divergence/realization/shunt_ray_realization_l88/doors/stationary_value_equality/_index|L88's
stationary-value-equality door]] respectively; the level-3 extension is
[[theory/g2_divergence/realization/L113_level3_density_barrier/_index|L113]] (same
construction one level up, with the model projection that makes the ladder
monotone). The claim is recorded by its author (tier 0). This card describes a
fresh-context refutation review that matched every row clause including the
correction-of-record on the census semantics; re-derived the proof hostilely
(the lift tables with the all-dead forced class, the full weight argument with
its log-factor split, descent safety, the drop witness fully from scratch);
confirmed the evidence green both modes with five mutation probes convicting red
and fast; and mounted original attacks (a two-sided Collatz-Wielandt bracket on
the live-block restriction pinning the Perron root, exact trace certificates
separating the 24 non-minimal schedules, an independent cap-constant
recomputation, and census margin-stability probes) that failed to refute the
claim. The review discovered the certified minimum is an exact 3-WAY TIE --
{1->4, 4->b, 7->2} for b in {0, 3, 6} have byte-identical live blocks,
dead-block routing cannot move the Perron root, and the statement is unaffected
(it never claims uniqueness) -- now recorded in [_proof.md](_proof.md) and
checked tie-aware in the evidence (the old first-hit sweep passed only by
enumeration order); the mirror corroboration is upgraded to tie-set-to-tie-set.
A tautological fragment check was also replaced. The review's harness is
retained verbatim, with its census-legs companion, under
[[theory/g2_divergence/realization/L89_level2_density_barrier/evidence/verify/_index|evidence/verify/]]
as reviewer legs, without a report or grade, so they confer no tier.

## Roadmap

- [ ]
  [[research/g2_divergence/realization/level2_density_barrier_l89/doors/enriched_level2_witness/_index|enriched_level2_witness]]
  -- M* unchecked against the local per-class cap (viii); the (viii)-enriched
  level-2 question is open.
- [ ] Value equality gamma-model_2 = gamma*_2 -- open behind
  [[research/g2_divergence/realization/shunt_ray_realization_l88/doors/stationary_value_equality/_index|L88's
  stationary-value-equality door]].
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject revision, paths, verdict) and
  a distinct grader's grade retained under `evidence/verify/`; the reviewer
  harness retained there is a leg, not a report.

**Next:**

1. [[research/g2_divergence/realization/level2_density_barrier_l89/doors/enriched_level2_witness/_index|enriched_level2_witness]]
   -- check M* against (viii): either the barrier upgrades to the enriched list
   for free or the collision demands a hardened witness.
2. Push the value-equality question at k = 2 through
   [[research/g2_divergence/realization/shunt_ray_realization_l88/doors/stationary_value_equality/_index|L88's
   door]] -- the level-2 bracket is the natural first test case.

## Research

Approaches and exploratory work concerning L89 are collected in
[[research/g2_divergence/realization/level2_density_barrier_l89/_index|its research collection]].
