---
name: theory/g2_divergence/c2/L162_pin_graft_calculus
desc: |
  L162 (pin-graft calculus): disjoint unions of R1 element models
  stay in class (i)-(v)+(vii) unconditionally and satisfy the cap
  (vi) under the composition law K1/c1 + K2/c2 <= 1; counting
  exponent = max of components'. Corollary at k = 2, eps = -1: the
  value-pin (vii''_{2,A}) costs nothing for A >= 907 -- the steered
  witness M* alone carries it; floor 894 by root-size uniformity;
  open band [1, ~894) at exponent grade. Proved; map: T_eps (3n+-1)
  shortcut.
tags: []
sources: []
id: L162
statement: |
  Work with the shortcut maps T_eps (eps in {+1, -1}) on positive
  integers, the level-k congruence-counting class (i)-(vii) of L15,
  the value-pinned anchor (vii''_{k,A}) of L57, and element models
  in the sense of Definition R1 (rational sizes >= 1, exact size
  laws; L88, restated in _proof.md). (a) Forest graft: a disjoint
  union M1 u M2 of R1 element models of (i)-(v)+(vii) at one level
  and sign satisfies (i)-(v)+(vii) unconditionally, and satisfies
  the cap (vi) whenever the components carry cap data (K1, c1),
  (K2, c2) -- exact rationals with N_Mi(x) <= Ki x/ci for all
  x >= 1, ci the root size -- obeying the composition law
  K1/c1 + K2/c2 <= 1; the union's counting exponent is the max of
  the components'. (b) Grammar stratification: within the pinned
  enrichment grammar G_k (L151), homogeneous and >=-constant G1
  atoms and the G3 value-pin are graft-stable; <=-constant G1 atoms
  are the exact boundary (the graft algebra inflates L <= R + q to
  L <= R + 2q, and the inflation is realized); G2 occupancy-window
  caps are not inherited by multiset counts -- element-disjointness
  across components is the named graft hypothesis -- and no true
  sub-automatic occupancy-1 window cap exists at k = 2, either sign
  (ancestor pairs (64, 73) under 3n+1 and (2, 11) under 3n-1, both
  same-class mod 9 at spacing 9). (c) Pin-graft theorem: for a
  graft-stable enrichment X true in T_eps, if M1 models
  (i)-(vii)+X with cap data and counting exponent gamma_1 < 1, and
  M2 models (i)-(vii)+X with cap data and a class-1 element of size
  <= A, and the composition law holds, then M1 u M2 models
  (i)-(vii) + X + (vii''_{k,A}) at counting exponent
  max(gamma_1, gamma_2). (d) Corollary (k = 2, eps = -1): for every
  A >= 907 the class (i)-(vii) + (vii''_{2,A}) admits a witness
  model with counting exponent <= log2(191/125) < 6118/10000 -- the
  steered witness M* of L89 itself, whose root is a class-1 element
  of size 907 and whose cap constant K = C0/(1 - 191/250)^2
  satisfies the exact comparison K < 907; root-size uniformity of
  the cap form, under a sharper certificate of the same Perron
  bound (_proof.md section 5), extends the floor to every rational
  A >= 894. For A in [1, 894) the pin is satisfiable in-class (the
  true data of tree_{-1}(1), whose element 1 lies in class 1) but
  with no exponent certificate: the band is open at exponent grade.
  [map: T_eps shortcut, both signs; witnesses at eps = -1]
status: proved
tier: 0
depends_on: [L15, L16, L57, L88, L89]
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T22:47:23Z
---

# theory/g2_divergence/c2/L162_pin_graft_calculus

[[theory/g2_divergence/c2/_index|..]]

[[theory/g2_divergence/c2/L162_pin_graft_calculus/_proof|_proof]]: Proof of L162: the forest-graft lemma (axiom-by-axiom), the
cap-composition law, graft stability of the enrichment grammar
with the <=-constant boundary, the G2 integrality dichotomy, the
pin-graft theorem, and the k = 2 corollary that the value-pin
costs nothing above the cap constant.

[[theory/g2_divergence/c2/L162_pin_graft_calculus/evidence/_index|evidence/]]: Machine evidence for L162: fresh Perron certificate for the
transpose of L89's steered-schedule matrix (corroborates the
Perron bound, not a cap constant), cap-composition arithmetic at
roots 907/1814, forest-box R1 law and count-additivity checks,
anchor and pin, G1 stability instances with the <=-constant
inflation exhibit, and the G2 integrality dichotomy data. Exact
arithmetic; ~0.1 s quick, ~1 s full.

***

**Significance.** This claim is the composition calculus of the barrier
program: it settles when witness models of the congruence-counting
class can be COMBINED -- grafted -- without leaving the class or losing
their exponent certificates. Its theorem form answers the G3 factor of
the missing-ingredient question (L151, this theme) relative to
graft-stable enrichments: adding a value-pin to level data costs no
counting exponent wherever a pinned component can be grafted under the
cap-composition law -- and at k = 2, eps = -1 not even a graft is
needed, because the certified witness of
[[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]]
carries its own pin from
size 907 up. The lemma stratifies the whole enrichment grammar by
graft behavior, and the two places the calculus provably stops --
<=-constant atoms (the 2q inflation) and G2 window caps (multiset
counts double; element-disjointness is a genuine hypothesis) -- are
named boundaries, not gaps: they tell the missing-ingredient hunt
exactly where a graft-breaking enrichment would have to live.

**How to verify.** [_proof.md](_proof.md) is self-contained: Definition
R1 restated, the forest lemma proved axiom-by-axiom, the grammar
stability algebra, the G2 integrality dichotomy, the pin-graft
theorem, and the corollary with its exact constants. `evidence/main.py`
machine-checks every load-bearing computation in exact
integer/Fraction arithmetic: a fresh Perron certificate for the
steered schedule (power iteration to entrywise T v <= (191/250) v,
independent of any prior implementation, but for the transpose of L89's
matrix -- see Standing), the cap-composition
arithmetic at roots 907 and 1814, per-element R1 law verification on
a two-component forest box with exact count additivity, the anchor ray
and pin element, G1 stability instances with the <=-constant inflation
exhibited, and the G2 dichotomy data (rational sub-9 spacings in the
unfolding box vs the integer spacing lemma and the true-tree pairs
(64, 73), (2, 11) and triple (64, 73, 82)).

**Honesty: what is cited, what is fresh.** The corollary's exponent
leg rides the certified witness M* of L89 -- its Perron certificate
lam = 191/250, its per-vector cap constant K < 907 (about 896.4 for
L89's committed vector, per L89's proof), and its R1-exact modelhood
are dependency inputs, cited not re-derived. This page's own content
-- the forest lemma, the stability stratification, the theorem, and
the instantiation -- is re-derived in full. Cap constants are
per-vector. The dependency grade supports the floor 907 and, by
root-size uniformity, every A at or above L89's constant (about
896.4); the floor 894 rests on a sharper certificate of the same
bound, displayed with its nine exact inequalities in _proof.md
section 5 (cap constant 3091250/3481 = 888.03...). The machine
evidence's FRESH vector does not check that certificate: it certifies
the transposed matrix, for which sum(v)/v_root is not a cap constant
(see Standing).

**The open band.** Between the in-class pin floor A = 1 (attained by
the true data of tree_{-1}(1), which carries no exponent certificate;
[[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_index|L57]]'s
union-of-true-trees floor A = 8 is a +1 statement, its witnesses being
negation pullbacks) and the cap constant ~894, no certified-exponent
pinned model is known.
[[research/g2_divergence/c2/pin_graft_calculus_l162/doors/close_the_subfloor_band/_index|The close-the-subfloor-band door]]
records the two outcomes and why either sharpens the missing-ingredient
characterization.

**Dependency roles.**
[[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15 supplies
the class axioms (i)-(vii) the graft calculus composes over]];
[[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88
supplies Definition R1, the element-model sense in which every
grafted component is a model]];
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16
supplies the negation transport used to scope the plus-side pin
transported from the eps = -1 corollary's witness, and its
class-seeing transfer boundary]].

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L162 as the barrier program's composition calculus: when witness
models graft without losing exponent certificates, settling the G3
pin factor above the cap constant]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md) over the named dependencies; the corollary was
sharpened during its original adversarial scrutiny (the first form
took A >= 1814 via a two-copy graft; the graft is unnecessary --
M*'s own root carries the pin, and the two-copy instance stands a
fortiori), and the G2 leg was repaired under the same scrutiny (an
earlier form claimed forests inherit occupancy caps automatically,
which is false under multiset counting -- element-disjointness is
the honest graft hypothesis). Both lessons are kept on this page.
Machine evidence green end to end.

Recorded by its author (tier 0). This card describes a fresh-context
refutation review -- the filed statement matched to the registry row
across all four parts (the forest graft with the exact cap-composition
law, the grammar stratification with the G2 element-disjointness
hypothesis, the sub-automatic occupancy-1 refutation both signs with the
named pairs, and the audit-sharpened corollary with the A >= 907 pin,
the 894 floor, and the honest open band), the tiering caveat and both
original-scrutiny lessons confirmed carried, Lemmas 1-3, the theorem,
and the corollary re-derived hostilely (the L89 interface
cited-not-rederived exactly as declared, standing conditional on L89's
tier; no circularity through L151, which is consumed as a definition
only), both evidence modes green with bounded iteration and red-fast
mutation teeth (the fresh-Perron leg independently certifies a vector
with K <= 894 from scratch), and five original attacks (the exponent
decimalization certified by pure integer powers, the refutation pairs
and triple verified under both the full and shortcut maps, a 231-pair
spacing-9 abundance sweep showing the named pair is no fluke, a
300-instance exact property test of the graft algebra, and the
cap-composition arithmetic at 907/1814/894) -- that failed to refute the
claim. No second-route keeper was flagged: the evidence's fresh-Perron
leg already provides the independent second route this claim needs. No
record of that review (revision, scope, verdict, grade) is retained
under `evidence/verify/`, so it confers no tier.

On 2026-10-07 a review of this card against L89 found that the corollary's
894 floor had no retained certificate. L89's proof puts its committed
vector's cap constant at about 896.4 (recomputed: 896.42), not 893.9...,
so re-seeding M* at root size A is certified only for A at or above that
constant. The fresh-Perron leg power-iterates (T v)_a = (1/2) v_{2a} +
(3/2) v_{sigma*(a)}, the transpose of L89's T (rows children, columns
parents); its vector fails L89's entrywise inequality at classes 0, 2
and 4, and for the transposed certificate the cap form needs
C0 = v_root/min(v), not sum(v)/v_root, so its "K <= 894" check certifies
nothing about M* (it does corroborate the Perron bound, since a matrix and
its transpose share their spectral radius). The A >= 907 corollary is
unaffected, since L89's evidence checks K <= 907 exactly; the 894 floor
rests on the sharper certificate below, whose nine inequalities are
displayed in _proof.md but checked by no machine evidence. On 2026-10-07 the statement's floor clause was corrected from
"root-size uniformity of the certificate" to "root-size uniformity of the
cap form, under a sharper certificate of the same Perron bound", the proof
displaying a vector v with T v <= (191/250) v entrywise under L89's T and
cap constant 3091250/3481 < 894 (L89 _proof.md sections 2 and 3: the cap
form is per-vector); and its band clause was corrected from "A in [8, 894)
... (L57's floor witnesses)" to "A in [1, 894) ... (the true data of
tree_{-1}(1))", since L57's floor-8 witnesses (Theorem 6 there) are negation
pullbacks modelling the +1 axioms, while L57's Definition 1 records that the
true tree of 1 contains 1 itself.

## Roadmap

- [ ]
  [[research/g2_divergence/c2/pin_graft_calculus_l162/doors/close_the_subfloor_band/_index|close_the_subfloor_band]]
  -- A in [1, ~894): pin satisfiable in-class, no exponent certificate known.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none.

**Next:**
1. Machine-check the sharper Perron vector of _proof.md section 5,
   oriented as L89's T (the machine evidence's fresh vector is for the
   transpose and certifies no cap constant).
2. Hunt a certified-cap component with a class-1 element below ~894
   and graft it under the cap-composition law -- the exact shape the
   pin-graft theorem prepares.
3. Failing both, attack the other side: prove the pin must cost
   exponent somewhere in the band -- either outcome sharpens the
   missing-ingredient characterization (L151).

## Research

Approaches and exploratory work concerning L162 are collected in
[[research/g2_divergence/c2/pin_graft_calculus_l162/_index|its research collection]].
