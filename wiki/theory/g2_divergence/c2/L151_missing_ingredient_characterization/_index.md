---
name: theory/g2_divergence/c2/L151_missing_ingredient_characterization
desc: |
  L151 (missing-ingredient characterization): Hypothesis MI -- kept
  a HYPOTHESIS -- names the weakest extra input for exact cover as
  (value-pin below the level floor) x (unbounded-depth affine-cut
  data), neither alone. Proved package: the both-signs pin lemma (1
  is a T_eps fixed point on both signs), the falsifier terminal
  form (chain identity; sign asymmetry lives in CLOSED relations;
  the +1 witness statement is the cycles half), and the flank map.
  Map: accelerated odd map, both signs.
tags: []
sources: []
id: L151
statement: |
  Setting: the congruence-counting method class (i)-(vii) over
  level-k classes (L15), the realization frame R1 (L88), and cut
  families in the affine sense of L133 (depth-indexed affine
  inequalities frac(.) >= log2(rational) against the 2-3 lattice).
  Map convention: the accelerated odd map
  T_eps(u) = (3u + eps)/2^{v_2(3u+eps)} on odd positive integers,
  sign eps in {+1, -1}. This claim is a characterization package
  around a hypothesis; the hypothesis is asserted only as a
  hypothesis. (I) HYPOTHESIS MI (a hypothesis, NOT a theorem, and
  nothing in this claim promotes it): the weakest additional
  arithmetic input that, added to the congruence base (i)-(vii),
  suffices to upgrade class-sound density lower bounds to exact
  basin-anchored cover in toy systems is the CONJUNCTION of (MI-a)
  a value-pin BELOW the level floor -- anchoring data at the class
  of 1 at threshold A < 3^k - 1, below what floor-scale pins can
  supply -- and (MI-b) affine-cut data at UNBOUNDED depth -- extra
  input carrying data beyond any fixed lattice resolution (that
  much is forced; the per-chain affine offsets as the carrier is
  the natural proposal, not forced) -- on top of the congruence
  base; neither factor alone. (II) PROVED PACKAGE (this claim's
  theorem content). (a) Both-signs pin lemma: 1 is a fixed point of
  T_eps on BOTH signs (T_{+1}(1) = 1 with doubling count 2,
  T_{-1}(1) = 1 with doubling count 1), so the value-pinned anchor
  object at the class of 1 exists in the true backward system of
  both signs with the same floor-scale transport behavior (L16);
  since exact cover provably fails under 3n-1 (non-root cycles
  exist), no missing-ingredient characterization can locate the
  +1/-1 asymmetry in the EXISTENCE of the bare pin at 1 -- the
  sign-sensitivity must enter through the cut family or the
  conjunction. (b) Falsifier leg, terminal form: along any T_eps
  chain u_0 -> ... -> u_L with doubling counts a_i and A = sum a_i,
  prod_{i<L} 3u_i/(3u_i + eps) = 3^L u_0/(2^A u_L); for L >= 1 the
  product is a 2-3-lattice point iff u_0 = 3^{v_3(u_0)} u_L, so for
  3-coprime u_0 on-lattice deposits are EXACTLY the closed chains,
  while 3-divisible u_0 gives sign-symmetric 3-power tails that
  deposit on-lattice without closing (lattice VALUES collide across
  the two kinds; every asymmetry form is phrased on closed-chain
  STRUCTURE). The sign asymmetry lives in CLOSED relations exactly:
  the -1 family has non-root closed on-lattice relations ({5,7}
  depositing 9/8 = 3^2/2^3 at (L,A) = (2,3); the 17-cycle
  depositing 2187/2048 = 3^7/2^11 at (7,11)), the root relation
  exists on both signs (3/4 at +1, 3/2 at -1), and the WITNESS
  STATEMENT "the +1 cut family has no non-root closed relation" is
  EQUIVALENT to the no-nontrivial-3n+1-cycles half of the
  conjecture -- so the falsifier leg is never closable below
  resolution grade and its honest terminal standing is
  in-box-verified plus cycles-half equivalence. (c) Flank map at
  stated grades: floor-scale-pin-alone adds nothing (L57: the
  co-completeness barrier survives value-pinned anchoring at every
  threshold A >= 3^k - 1); the named parity/word channel is dead by
  entailment (L132); the pure-lattice case of (MI-b) necessity
  holds at every depth (L152: per-depth straggler nonemptiness);
  sufficiency's h = 1 BOOKKEEPING half holds on the +1 side (L133,
  +1 side only: the affine state sigma_1 determines one generation
  exactly, zero discarded mass, and its pullbacks determine
  generation g on an affine filtration growing per generation;
  no pin is consumed). The COVER half
  (residual emptiness) and the affine-refinement case of (MI-b)
  necessity (a finite family of affine cuts fixed independently of
  the node; node-dependent families are decided on the +1 side by
  L133(b)'s sigma_1) are OPEN and asserted by nothing here. (III) MI-1
  (named open target, NOT asserted): with enrichments pinned to the
  grammar G_k -- (G1) benchmark-free difference atoms, (G2) local
  window caps, (G3) the value-pin at a named class with threshold
  A >= 3^k - 1 -- the statement that for every k, sign, and X in
  G_k, the class (i)-(vii)+X admits a witness model with counting
  exponent < 1 whenever (i)-(vii)+(X minus its G3 atoms) does; its
  G3 factor is proved conditionally on the graft-stable fragment
  (L162), with proven instances at k = 2, eps = -1, X empty,
  A >= 907. [map: accelerated odd map T_eps, both signs; class
  levels 3^k]
status: proved
tier: 0
depends_on: [L15, L16, L57, L88, L132, L133, L152, L153, L162]
created: 2026-07-23T22:55:00Z
updated: 2026-10-07T22:50:03Z
---

# theory/g2_divergence/c2/L151_missing_ingredient_characterization

[[theory/g2_divergence/c2/_index|..]]

[[theory/g2_divergence/c2/L151_missing_ingredient_characterization/_proof|_proof]]: Proof of L151's proved package: the both-signs pin lemma (two
fixed-point computations plus the transport clause), the chain
identity with the corrected on-lattice dichotomy, the explicit -1
closed relations, the witness equivalence that makes the falsifier
leg terminal, and the flank map with per-leg citations.

[[theory/g2_divergence/c2/L151_missing_ingredient_characterization/evidence/_index|evidence/]]: Machine evidence for L151: the chain identity on assorted chains
(both signs, closed and open), the both-signs pin computations,
the {5,7} and 17-cycle relations re-derived from orbit machinery,
an independent box-scoped cycle census, the closed-vs-open lattice
dichotomy on an exhaustive fertile-start box, and the 3-power-tail
counterexamples. Exact arithmetic; ~0.2 s quick, ~15 s full.

***

**Significance.** This claim is the missing-ingredient (MI)
characterization: the point where the barrier program's negative
results are assembled into a single named hypothesis about what extra
arithmetic input a completed cover theorem must consume, together
with the proved flanks that pin the hypothesis's shape from every
side. The barrier theorems say what the congruence base cannot do
([[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_index|L57]]:
floor-scale pins add nothing;
[[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]]
and
[[theory/g2_divergence/realization/L113_level3_density_barrier/_index|L113]]:
at k = 2, 3 the class certifies no counting exponent above a cap
below 1, hence never positive density); the
elimination theorems say which enrichment channels are empty
([[theory/g2_divergence/c2/L132_rd_entailment_elimination/_index|L132]]:
the parity/word channel is entailed); the necessity theorems say
what any sufficient extra input must carry
([[theory/g2_divergence/c1/L152_straggler_nonemptiness/_index|L152]]:
fixed-depth lattice data never closes the cover). Hypothesis MI is
the conjunction those results triangulate. The claim keeps the
claim/hypothesis split loud: the hypothesis is filed as a
hypothesis, and the theorem content is the proved package around it
-- the both-signs pin lemma, the falsifier leg's terminal form, and
the flank map.

**The falsifier twist.** The pin lemma is deliberately small and load-bearing:
because 1 is a fixed point of the accelerated odd map on both signs, the bare
anchor object exists under 3n-1 too -- where cover fails -- so MI-a alone can
never be the sign-seeing ingredient. The falsifier leg then locates the +1/-1
asymmetry exactly: by the chain identity (the multiplicative form of
[[theory/g2_divergence/c1/L153_offset_sum_telescope/_index|L153]]'s telescope, cited
here in its corrected scope), on-lattice deposits split into closed chains and
sign-symmetric 3-power tails, the -1 family owns genuinely non-root closed
relations, and the +1 family's lack of them is equivalent to the cycles half of
the conjecture. The falsifier leg is thereby terminal: it names precisely which
resolution-grade input any completed MI theorem must consume, and it cannot be
closed below that grade -- closing it outright is
[[research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/close_the_falsifier_outright/_index|walled]]
by the equivalence theorem itself.

**How to verify.** [_proof.md](_proof.md) is self-contained for the
proved package: the two fixed-point computations, the chain identity
with its one-line proof, the corrected on-lattice dichotomy, the
explicit -1 relations re-derived from orbit machinery, the witness
equivalence, and the flank map with per-leg citations.
`evidence/main.py` re-derives every machine-checkable instance
fresh: the identity on assorted chains (both signs, closed and
open), the fixed points and root relations, the {5,7} and 17-cycle
relations from orbit computation, an independent box-scoped cycle
census, the closed-versus-open lattice dichotomy on an exhaustive
fertile-start box, and the 3-power-tail counterexamples.

**Honesty.** Hypothesis MI is a hypothesis; no sentence in this
claim asserts the conjunction as a theorem, and the proved flanks
support without promoting. Within (MI-b), what is forced is only
that the extra input carries data beyond any fixed lattice
resolution; the affine offsets as carrier are a proposal. The
sufficiency leg claims the h = 1 bookkeeping half only -- the cover
half is the depth-uniformity gap
([[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]]'s residual
obstruction) and stays open behind
[[research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/close_the_cover_half/_index|the cover-half door]]. The -1 census is
box-relative (supports with min element <= 10^5 and period <= 10^4);
exhaustiveness beyond the box is not claimed. MI-1 is a named open
target with its quantifier pinned to the grammar G_k -- the pinning
is part of the statement because the unpinned form admits
linear-benchmark atoms and is unclaimable (either trivially false
or equivalent to the open density question); the conditional G3
progress lives in
[[theory/g2_divergence/c2/L162_pin_graft_calculus/_index|L162]].

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L151 as the barrier program's assembly point: the named hypothesis its
negative results triangulate, with the proved flanks pinning the
missing ingredient's shape from every side]].

**Standing.** The proved package stands on
[_proof.md](_proof.md)'s self-contained argument plus the cited
theorem legs at their own grades: L57 and
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]] as
proved inputs
(necessity pin flank; transport clause), L132, L152,
[[theory/g2_divergence/c1/L133_boundary_consumption_transitions/_index|L133]]
(sufficiency's h = 1 bookkeeping half), L153 as
proved legs filed in this corpus (L153 consumed in its corrected
form only -- the original "on-lattice iff cycle" reading is false,
refuted by the 3-power tails, and the corrected dichotomy is what
this claim states and checks). The setting is consumed as
specification, never as theorem:
[[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]]'s class
axioms (i)-(vii) and
[[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88]]'s
Definition R1 name the objects Hypothesis MI quantifies over.
Machine evidence green end to end.
The open flanks -- MI-1 in the pinned grammar, the
affine-refinement case, the cover half -- are doors, not claims.
On 2026-10-07 the statement's (II)(c) gloss of L133 was corrected
from "pin + unbounded-depth cuts + congruence base give exact
self-propagation with zero discarded mass" to the +1-side
one-generation determination by the affine state sigma_1 on a
growing affine filtration, with no pin consumed (L133 statement
(b) and its +1-side scope note); the sufficiency bookkeeping flank
is weakened to the +1 side. On 2026-10-07 the statement's (II)(c)
open affine-refinement case was corrected from the unqualified
"affine-refinement case of (MI-b) necessity" to a finite family of
affine cuts fixed independently of the node, since node-dependent
families are decided on the +1 side by sigma_1 (L133 statement (b);
the affine-refinement door's target).

Recorded by its author (tier 0). This card describes a fresh-context
refutation review -- fidelity checked against the old proof page's full
statement (the row's is truncated): the (I) Hypothesis MI conjunction
preserved verbatim with the audit-mandated forced/proposal split and the
hypothesis-not-theorem fencing loud in-statement, (II)'s proved package
and (III)'s MI-1 pinned-grammar target matched including the A >= 907
conditional instance via L162, the L153 corrected-scope caution
confirmed carried; the proved package re-derived hostilely (both
fixed-point computations, the one-line telescoping chain identity, the
corrected dichotomy from 3-indivisibility of T_eps images, the witness
equivalence both directions, flank-map citations at their stated grades;
no circularity -- L162 is consumed only for MI-1's conditional G3 factor
and cites L151 only for the grammar definition); both evidence modes
green with negative controls (the 3-power-tail counterexamples that
killed the original L153 reading) and red-fast mutation teeth; and five
original attacks (the chain identity property-tested on 400 random
chains both signs in exact rationals, the dichotomy exhaustive on odd
starts to 3001 including 3-divisible ones, all four named relations
re-derived from independent orbit machinery, an independent -1 cycle
census finding exactly the three known cycles, and an in-box +1 witness
sweep finding zero non-root closed chains) -- that failed to refute the
claim. No second-route keeper was flagged: the evidence already carries
an independent census and the tail counterexamples. No record of that
review (subject paths and date, scope, verdict, grade) is retained
under `evidence/verify/`, so it confers no tier.

## Roadmap

- [ ]
  [[research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/prove_mi1_in_the_pinned_grammar/_index|prove_mi1_in_the_pinned_grammar]]
  -- the G3 factor is conditional on L162's graft-stable fragment; the
  three-part residual is exact.
- [ ]
  [[research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/decide_the_affine_refinement_case/_index|decide_the_affine_refinement_case]]
  -- MI-b's necessity beyond the pure-lattice case for a node-independent
  finite family of affine cuts, open both sides (cuts whose number grows
  with the node already decide one generation: L133(b)'s sigma_1).
- [ ]
  [[research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/close_the_cover_half/_index|close_the_cover_half]]
  -- sufficiency's residual-emptiness half, exactly L56's depth-uniformity gap.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  paths, the date and its verdict, graded by a separate grader. The review
  described in Standing has none.

**Next:**
1. Attack MI-1's exact three-part residual (<=-constant G1 atoms, G2
   occupancy caps under grafting, the sub-floor band) -- the G3 factor
   already stands conditionally via L162.
2. Decide the affine-refinement case: does a finite family of affine
   cuts at fixed depth, fixed independently of the node, evade the
   straggler obstruction that kills pure-lattice data (L152)? Cuts
   whose number grows with the node already do: L133(b)'s sigma_1
   carries three affine bits per window slot at depth <= 2.
3. Push the cover half only through the depth-uniformity gap it
   reduces to -- any h = 1 statement is provably silent there.

## Research

Approaches and exploratory work concerning L151 are collected in
[[research/g2_divergence/c2/missing_ingredient_characterization_l151/_index|its research collection]].
