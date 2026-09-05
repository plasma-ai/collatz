---
name: theory/g2_divergence/c2
desc: |
  Congruence-counting barriers: the level-k counting class with its
  certified growth exponents, and the negation-transfer isomorphism
  with its standing falsifier.
tags: []
sources: []
created: 2026-07-23T20:36:25Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/c2

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/c2/L132_rd_entailment_elimination/_index|L132_rd_entailment_elimination/]]: L132 (R-d entailment elimination): the parity-of-E-runs axiom
(ix)_par -- the parity-rigidity candidate for what R1 "forgets"
-- is ENTAILED by R1's (E)/(O) laws at every level, both signs,
every schedule; as an enrichment it is empty: the parity/word
channel is killed. Corollary: the class per-depth ceiling
self-improves by ~2^d. The missing-ingredient hunt narrows to the
value/anchor channel. Proved; map: R1 element models (abstract),
uniform in level and sign.

[[theory/g2_divergence/c2/L151_missing_ingredient_characterization/_index|L151_missing_ingredient_characterization/]]: L151 (missing-ingredient characterization): Hypothesis MI -- kept
a HYPOTHESIS -- names the weakest extra input for exact cover as
(value-pin below the level floor) x (unbounded-depth affine-cut
data), neither alone. Proved package: the both-signs pin lemma (1
is a T_eps fixed point on both signs), the falsifier terminal
form (chain identity; sign asymmetry lives in CLOSED relations;
the +1 witness statement is the cycles half), and the flank map.
Map: accelerated odd map, both signs.

[[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15_congruence_counting_class/]]: L15 (congruence-counting class): backward residue systems of the
shortcut maps T_eps = n/2 | (3n+eps)/2 at levels 3^k, the
split-adversary game, and certificate soundness: a certificate
yields #tree_eps(b)(x) >= C x^gamma for any base b meeting a unit
class mod 3, sign-uniformly. Level 1 provably certifies nothing
(gamma*_1 = 0); certified exponents 283/1000 (k=2), 3881/10000
(k=3), 1093/2500 (k=4). Proved; map: T_eps (3n+-1) shortcut.

[[theory/g2_divergence/c2/L162_pin_graft_calculus/_index|L162_pin_graft_calculus/]]: L162 (pin-graft calculus): disjoint unions of R1 element models
stay in class (i)-(v)+(vii) unconditionally and satisfy the cap
(vi) under the composition law K1/c1 + K2/c2 <= 1; counting
exponent = max of components'. Corollary at k = 2, eps = -1: the
value-pin (vii''_{2,A}) costs nothing for A >= 907 -- the steered
witness M* alone carries it; floor 894 by root-size uniformity;
open band [8, ~894) at exponent grade. Proved; map: T_eps (3n+-1)
shortcut.

[[theory/g2_divergence/c2/L164_level4_barrier_bracket/_index|L164_level4_barrier_bracket/]]: L164 (level-4 barrier bracket): 321/500 <= gamma*_4 <= 1 +
log2(44769/50000) < 8406/10000 for the level-4 congruence-counting
class (i)-(vii) -- floor by windowed-descent certificates (window
depth 78, both signs, identical value), ceiling by the steered
witness's Perron certificate lam = 44769/50000. Strict rise over
the k = 2 ceiling: 321/500 > log2(191/125), an exact two-point
comparison; monotonicity in k not asserted. Proved; map: T_eps
(3n+-1) shortcut.

[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16_negation_transfer_isomorphism/]]: L16 (negation transfer): a -> -a mod 2^j 3^k is an isomorphism of
the 3n+1 and 3n-1 backward level systems; certificates and
derivability transport with identical rate. Corollary (standing
falsifier): no level-k congruence-counting derivation certifies
co-x^delta completeness of the tree of 1 for delta below the
certified exponent, because true 3n-1 data (three disjoint trees)
pulls back to a +1 model. Proved; map: T_eps (3n+-1) shortcut.

[[theory/g2_divergence/c2/L432_level4_steered_witness/_index|L432_level4_steered_witness/]]: L432 (level-4 steered witness): steering rigidity at level 4 (27
available classes mod 81, 3 lifts each forming one class mod 27,
partitioning Z/81, all realized by integer predecessors); the
steered-witness lemma -- schedule + positive left Perron
certificate (v, lam), lam < 1, root size >= C0/(1 - lam)^2 give
an R1 element model with counting exponent <= 1 + log2(lam); and
the searched witness sigma_4 at eps = -1, lam = 44769/50000,
root size 5161302. Proved; map: T_eps (3n+-1) shortcut.

[[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_index|L57_quantified_anchor_barrier/]]: L57 (quantified anchor barrier): the co-completeness barrier of
L16 survives value-pinned anchoring of the class of 1 exactly down
to the threshold 3^k - 1 -- pullback witness attaining the floor,
matching floor lemma (no negation pullback goes below), a
per-derivation union form covering level mixing, and dilation
rigidity at thresholds below 2. Below the floor the question is
open at every level, including k = 1. Proved; map: T_eps (3n+-1)
shortcut.

[[theory/g2_divergence/c2/L58_window_schedule_certificates/_index|L58_window_schedule_certificates/]]: L58 (window-schedule certificates): the Krasikov-Lagarias window
schema formalized inside L15's certificate class -- variable-depth
words with size windows as coefficient-flow retirement schedules,
the flow soundness theorem (#tree >= C x^gamma, gamma =
log r / log Bhi, sign-uniform), trivial windows = L15 certificates
exactly, and the k = 1 emptiness persists. Certified windowed
exponents reach 917/2500 at k = 2 and 6887/10000 at k = 9 (partial
caps). Proved; map: T_eps (3n+-1) shortcut.

***

The c2 family is the congruence-counting barrier line: the level-k
congruence-counting class with certified per-level growth exponents
(L15), and the negation-transfer isomorphism (L16) whose standing
falsifier theorem pins exactly what fixed-level congruence data can
never certify about completeness of the tree of 1.
