---
name: theory/g2_divergence/div/L327_occupancy_criterion_capacity
desc: |
  L327 (occupancy criterion + capacity + the exact residual): the
  DIV floor IS the statement "no divergent orbit has non-summable
  dyadic occupancy sum V_j/2^j = inf"; any summable-density
  occupancy bound closes the floor on its orbit; capacity
  V_j <= 2^j/3 + 3 always; and STRUCTURAL LOCALIZATION --
  packing/sieve arguments of ANY modulus cap density at a constant
  and can NEVER reach summability, so the closer must couple
  occupancy across scales. Proved; map: T / Syracuse odd points.
tags: []
sources: []
id: L327
statement: |
  Let (x_p) be the odd points of a positive T-orbit (T(x) = (3x+1)/2
  for odd x, x/2 for even x; Syracuse form and the occupancy counts
  V_j = #{p : x_p in [2^j, 2^{j+1})} as in L325). (a) PARTIAL-FLOOR
  CRITERION: if the orbit has pairwise distinct odd values and
  V_j <= 2^j a_j for all j >= j0 with sum_j a_j < infinity, then
  sum_p 1/x_p <= sum_{j<j0} V_j 2^{-j} + sum_{j>=j0} a_j < infinity:
  the reciprocal-sum floor holds on that orbit; any occupancy bound
  of summable-density shape slots in. (b) CAPACITY: the odd integers
  coprime to 3 in [2^j, 2^{j+1}) number at most 2^j/3 + 2, so on any
  positive orbit with pairwise distinct odd values V_j <= 2^j/3 + 3
  always, and V_j <= 2^j/3 + 2 for every block except the (at most
  one) block containing the orbit's first odd point. (c) EXACT
  RESIDUAL: the DIV floor is exactly the statement "no divergent
  positive T-orbit has non-summable dyadic occupancy
  sum_j V_j/2^j = infinity"; a DIV-face realization requires
  non-summable occupancy under the capacity of (b) -- occupancy
  within the constant factor 3 of full capacity is not needed
  anywhere; non-summability suffices, e.g. V_j ~ 2^j/j on average,
  or bounded-fraction occupancy on an infinite sparse set of scales.
  STRUCTURAL LOCALIZATION: a value-multiset packing or
  congruence-sieve argument at ANY fixed modulus caps per-block
  density at a CONSTANT (each nonempty allowed residue set has
  Theta(2^j) members per dyadic block), and a constant per-block
  density bound can never imply summability of sum_j V_j/2^j; hence
  sieve improvements sharpen constants and prices but cannot close
  the floor -- the closer must couple occupancy across scales.
  [map: T; odd points in Syracuse form; V_j counts distinct values
  automatically under the ambient distinct-values hypothesis]
status: proved
tier: 0
depends_on:
  - L325
created: 2026-07-23T23:40:00Z
updated: 2026-10-07T22:41:51Z
---

# theory/g2_divergence/div/L327_occupancy_criterion_capacity

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L327_occupancy_criterion_capacity/_proof|_proof]]: Proof of L327: the partial-floor criterion from the dyadic
bracket, the capacity count (two coprime-3 odds per six
consecutive integers, plus the mod-3 lemma), and the structural
localization -- fixed-modulus sieves leave Theta(2^j) of every
block admissible, so constant density caps can never reach
summability.

[[theory/g2_divergence/div/L327_occupancy_criterion_capacity/evidence/_index|evidence/]]: Machine evidence for L327: exhaustive per-block capacity counts
(coprime-3 odds <= 2^j/3 + 2 and >= 2^j/3 - 2), occupancy within
capacity on the four reference orbits, the criterion bracket
split, enemy-profile arithmetic (harmonic and sparse profiles
within capacity, non-summable), and the localization density
floor per residue class. Exact integer/Fraction arithmetic;
exit 0 = green.

***

**Significance.** The route-triage instrument of the reciprocal-sum floor
program. Clause (a) is the plug: any future occupancy bound of summable-density
shape immediately closes the floor on its orbit, through the dyadic form (5) of
the five-way equivalence of
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]] (consumed
for the equivalence (1)<=>(5) and, in (b), for the mod-3 lemma). Clause (b)
prices the enemy's room: capacity is a third of the block plus a constant.
Clause (c) is the theorem the whole lane navigates by -- it localizes the
obstruction. Because a sieve at ANY fixed modulus still leaves a constant
fraction of every block admissible, no packing argument alone can reach summable
density: the dead-end door
[[research/g2_divergence/div/occupancy_criterion_capacity_l327/doors/packing_as_closer/_index|packing_as_closer]]
records the route class this walls directly, while
[[research/g2_divergence/div/occupancy_criterion_capacity_l327/doors/return_word_counting/_index|return_word_counting]]
is walled by its own computed count, which has constant density and so meets
this ceiling (return pins read gap words, not a fixed-modulus value multiset);
the sieved packing cap
[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]] is the
constants-side instrument that remains fully alive (prices, never closure). What
survives the localization is exactly the program's live frontier: mechanisms
whose per-block cap DECAYS in j by coupling occupancy across scales -- the
run/entry machinery of the lane and the chain-pinning attack carried on L325's
program door. Since L683 proves the floor by another route, this lane is an
alternative approach to it, as L325's program standing records.

**What this claim does NOT assert.** No occupancy bound beyond capacity
is proved here -- (a) is a criterion, not a bound; the floor itself is
not proved here (it is proved separately by
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]], tier 0,
kernel-checked, by a route outside this lane). Nothing claims which
occupancies orbits realize: the enemy profiles named in (c) (V_j ~ 2^j/j
on average, or bounded-fraction occupancy on sparse scales) are
profile-level descriptions of what non-summability under capacity looks
like, not constructions of orbits. The localization walls packing as the
SOLE closing mechanism; it does not wall packing as a supplier of
constants, nor mechanisms that read orbit structure beyond the value
multiset.

**Statement notes (fidelity).** The capacity wording "always" is
relative to the ambient distinct-values hypothesis (stated in (b)):
V_j counts distinct values automatically, which is what the capacity
counts bound. The source page's companion route census (an exploratory enemy
profile and route menu, explicitly a non-claim in the source) is not
filed as claim content; its surviving routes are recorded as doors --
the two walled ones here, and the live/dormant program doors on L325.

**Proof shape.** [_proof.md](_proof.md) derives (a) from the dyadic
bracket of L325(c), (b) from a six-consecutive-integers count plus
the mod-3 lemma, and (c) from (a)+(b) with the localization made
precise: for any modulus q and nonempty allowed residue set, each
dyadic block holds at least a constant fraction of admissible
integers, so a sieve capacity bound has the shape V_j <= c 2^j with
c > 0 fixed -- compatible with divergence of sum V_j/2^j. Evidence:
exact capacity counts per block, occupancy sweeps on the four
reference orbits, the enemy-profile arithmetic, and the per-class
density floor ([evidence/](evidence/)).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L327 as the route-triage theorem of its floor lane: the floor localized
to dyadic occupancy, and every fixed-modulus packing route proved
constants-only -- the closer must couple scales]].

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md);
the statement's explicit criterion bound in (a) and its sharper
away-from-first-block capacity split V_j <= 2^j/3 + 2 in (b) are derived
there. The claim is recorded by its author (tier 0). This
card describes a fresh-context refutation review that matched the statement to
the row of record on all three clauses with both elaborations re-proved, and
checked the resolved "always"-capacity reading and the non-filed route census
against the record; re-derived every proof step hostilely (the bracket, the
six-consecutive-integers count with the mod-3 lemma, and the localization
meta-argument with its exact quantification over value-multiset sieves and its
dwell-coupling fence); found both evidence modes green with four mutation
probes convicting red and fast; verified both walled doors against the old
dead-route records including the reopen verdict's surviving material routed to
L325's spray door; and mounted three original attacks (capacity constants by
closed form for all j <= 2000 at every alignment, the localization density
floor by closed form to q <= 500, and an in-vivo sweep of 19,999 full orbits --
every block obeying the capacity bound, every non-first block the filed +2
strengthening, no non-first odd point divisible by 3) -- that failed to refute
the claim. The review's one finding is recorded here for the record: the
criterion-(a) machine leg is a self-declared tautological instance (honest but
weightless -- clause (a) quantifies over infinite orbits, which no machine
check reaches). The review's harness is retained verbatim under
[[theory/g2_divergence/div/L327_occupancy_criterion_capacity/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier. The
premise
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]] is
consumed at the standing on its own card: it reads tier 1, on the graded
refutation review retained under its own `evidence/verify/`. On 2026-10-07
the localization step in [_proof.md](_proof.md) was corrected from the
constant c = |S|/q (the integer density of the allowed classes; 2/3 at the
mod-3 instance) to the density of odd integers in the allowed classes
(|S|/(2q) for odd q, |S|/q for even q; 1/3 at the mod-3 instance, as in
(b)), counting admissible odd integers per block; the conclusion that c is
a fixed positive constant is unchanged.

## Roadmap

Nothing mathematical is open on this card itself: the surviving frontier
(cross-scale coupling; the per-gap pins consumed non-countingly) is
carried on L325's program doors, not here. Open:

- [ ] Tier 1 needs a retained record under `evidence/verify/` of an
  independent fresh-context refutation review (subject date, paths,
  verdict) graded by a separate grader; the retained reviewer harness under
  `evidence/verify/` is a leg, not a report.

**Next:**
1. Route any new occupancy bound through clause (a): a
   summable-density shape closes the floor on its orbit -- the plug
   is ready.
2. Direct closure attempts at mechanisms whose per-block cap decays in j, via
   [[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|spray_chain_pinning]]
   on L325; reopen a walled door here only by meeting its stated retriable
   condition.

## Research

Approaches and exploratory work concerning L327 are collected in
[[research/g2_divergence/div/occupancy_criterion_capacity_l327/_index|its research collection]].
