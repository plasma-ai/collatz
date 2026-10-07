---
name: research/g2_divergence/c2
desc: |
  The c2 family, the congruence-counting barrier line: the level-k
  congruence-counting class with certified per-level growth exponents,
  the level-4 barrier bracket and steered witness, the quantified anchor
  barrier, window-schedule certificates, the pin-graft calculus, and the
  negation-transfer isomorphism whose falsifier fixes what fixed-level
  congruence data can never certify about the tree of 1. The
  missing-ingredient characterization names, as a hypothesis, what
  must be added.
tags: []
sources: []
created: 2026-09-04T00:00:00Z
updated: 2026-10-07T21:32:31Z
---

# research/g2_divergence/c2

[[research/g2_divergence/_index|..]]

[[research/g2_divergence/c2/congruence_counting_class_l15/_index|congruence_counting_class_l15/]]: Extending the certified reach of L15's congruence-counting class: push
the fixed-game exponent ladder -- higher levels k, larger Bellman
search caps, richer weight seeds -- toward the question whether sup_k
gamma*_k = 1, either answer of which is structural for the whole
method family. The k = 4 two-sided bracket (L164) and the realization
caps at k = 2, 3 bound the arena; the windowed schema of L58 is the
proven way to extend rungs without leaving the class.

[[research/g2_divergence/c2/level4_barrier_bracket_l164/_index|level4_barrier_bracket_l164/]]: Moving the endpoints of L164's bracket 321/500 <= gamma*_4 <= 1 +
log2(44769/50000). Floor: deeper odd-depth window ladders past o = 18
(the staged search gained +0.004 to +0.005 per odd-depth step and
stopped at a compute limit, not a wall) and the partial-retirement
certificate family, untried at level 4. Ceiling: a better steering
schedule than the searched sigma_4 -- single- and pair-move local
search is exhausted; triples, annealing-style walks, and lifted
level-3 runners-up are untried.

[[research/g2_divergence/c2/level4_steered_witness_l432/_index|level4_steered_witness_l432/]]: Two routes beyond L432's searched level-4 witness. Open: a proved
positive-density lower bound for the true 3n-1 backward tree over the
{5, 7} cycle in place of any searched schedule, exhibiting the
class-versus-truth gap on a genuine orbit basin; no attack exists.
Dormant: native eps = +1 modelhood, not pursued because the +1 size
law s -> (2s - 1)/3 breaks the size-floor induction behind the -1
construction, while the L16 negation transport already carries every
stated consequence.

[[research/g2_divergence/c2/missing_ingredient_characterization_l151/_index|missing_ingredient_characterization_l151/]]: What L151's Hypothesis MI leaves to decide. Open: MI-1 in the pinned
grammar G_k (G3 factor proved conditionally on L162's graft-stable
fragment; three-part residual exact); the affine-refinement case of
MI-b's necessity (can a finite affine refinement at fixed depth evade
L152's straggler obstruction?); and sufficiency's cover half (residual
emptiness, L56's depth-uniformity gap). Walled: closing the falsifier
leg outright, equivalent to the no-nontrivial-3n+1-cycles half of the
conjecture.

[[research/g2_divergence/c2/negation_transfer_isomorphism_l16/_index|negation_transfer_isomorphism_l16/]]: Two open extensions of L16's negation transport. Strengthen the
co-completeness barrier to a density barrier by proving a
positive-density lower bound for tree_{-1}(5) or tree_{-1}(17): the
census suggests about 1/3, while no exponent above 6887/10000 (the
windowed k = 9 rung, L58) is proved in this corpus. And restate the anchor
axiom via odd-step elements so growth soundness extends to mixed
moduli 2^j 3^k, where transfer holds but the doubling orbit reaches
only (0 mod 2^j) x (unit mod 3^k).

[[research/g2_divergence/c2/pin_graft_calculus_l162/_index|pin_graft_calculus_l162/]]: Approaches to the band L162 leaves open: for A in [1, ~894) the
value-pin (vii''_{2,A}) is satisfiable in-class (the true data of
tree_{-1}(1)) but no certified-exponent witness model is known. The
door asks either for a certified-exponent R1 model with a class-1
element below the cap constant -- a sharper Perron vector, or a
certified-cap component grafted under the composition law -- or for
a proof that the pin must cost exponent in the band; either outcome
sharpens the missing-ingredient characterization.

[[research/g2_divergence/c2/quantified_anchor_barrier_l57/_index|quantified_anchor_barrier_l57/]]: Approaches to what L57 leaves open: whether the co-completeness
barrier survives value-pinned anchors below the pullback floor
3^k - 1, where no pullback or union-of-pullbacks countermodel
exists. The open door asks three questions -- a synthetic
below-floor model at k >= 2, the dilation band A in [2, 3^k - 1),
and a polylog-count witness for the k = 1 band A in [2, 8), which
lies at or above the k = 1 floor 2 and so has the pullback witness
-- while the walled door records that dilating a pullback model to
meet a sub-floor threshold is refuted by dilation rigidity for
every threshold A < 2.

[[research/g2_divergence/c2/rd_entailment_elimination_l132/_index|rd_entailment_elimination_l132/]]: Approaches to the residual L132 leaves after eliminating the parity
candidate: the improved class ceiling's per-depth base still exceeds
the true tree's by an O(d) term from the per-O slot budget
(d-coefficient 1 against 1/2). The door asks whether that delta is
accounting slack -- redo the slot bound with the telescoped size
product along the word -- or a genuine enrichment axis realized by a
worst-case schedule, which would then face the entailment check that
killed the parity candidate.

[[research/g2_divergence/c2/window_schedule_certificates_l58/_index|window_schedule_certificates_l58/]]: Computational programs inside L58's certified class of window-schedule
certificates; by soundness anything they find can only raise the
certified windowed ladder. One door completes the sweeps whose caps
bind (odd-cap at k = 6, 7, 8, both grid edges at k = 9, missing
trivial baselines, independent eps = -1 searches at k = 8, 9). The
other exercises the per-class partial-retirement schedules Definition
G1 admits but no search has run, a plausible carrier of the gap to
Krasikov-Lagarias's 0.84 alongside the binding caps.

***

The c2 family is the congruence-counting barrier line: the level-k
congruence-counting class with certified growth exponents, the level-4 barrier
bracket and the negation-transfer isomorphism whose falsifier fixes what
fixed-level congruence data can never certify about the tree of 1. The
missing-ingredient characterization names, as a hypothesis (Hypothesis MI), what
must be added.
