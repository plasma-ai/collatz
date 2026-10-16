---
name: christie_et_al_2020_classifying_minimal_vanishing_sums_roots_unity
title: "Christie–Dykema–Klep (2020): Classifying minimal vanishing sums of roots of unity"
desc: |
  A top-prime splitting test for vanishing and minimal vanishing sums of
  roots of unity, and a hand classification of the minimal vanishing sums of
  weight at most 16 into 76 types, all of height 1. Context for the leads
  that work with nondegenerate vanishing sums; not consumed.
tags: []
sources: []
license: reserved
created: 2026-09-18T02:43:17Z
updated: 2026-10-08T17:21:06Z
---

# Christie–Dykema–Klep (2020): Classifying minimal vanishing sums of roots of unity

[[_index|..]]

[[christie_et_al_2020_classifying_minimal_vanishing_sums_roots_unity/proposition_2_3|proposition_2_3]]: Christie, Dykema and Klep's criterion: a sum of roots of unity of
square-free order, split along powers of its top prime p into p subsidiary
sums, vanishes exactly when the subsidiary sums have equal values, and is
then minimal vanishing exactly when three listed conditions hold.

[[christie_et_al_2020_classifying_minimal_vanishing_sums_roots_unity/theorem_3_3|theorem_3_3]]: Christie, Dykema and Klep's hand classification, up to rotation, of the
minimal vanishing sums of roots of unity of weight at most 16 into 76
types, each listed with its top prime, weight partition and possible
parities of orders; all of them have height 1.

***

Louis Christie, Kenneth J. Dykema, Igor Klep, "Classifying minimal vanishing
sums of roots of unity," arXiv:2008.11268 (2020).

**Edition.** The copy read for this card is the arXiv preprint,
[arXiv:2008.11268v2](https://arxiv.org/abs/2008.11268v2) (16 December 2025). The
arXiv record names arXiv's non-exclusive distribution license
(arXiv:2008.11268), every other right reserved.

## Research digest

The paper defines the type of a vanishing sum recursively (Definition 2.4,
p. 4) and, in
[[christie_et_al_2020_classifying_minimal_vanishing_sums_roots_unity/theorem_3_3|Theorem 3.3]]
(p. 8, Table 1 on pp. 8--10), classifies by hand, up to rotation, the types
and the possible parities of orders of all minimal vanishing sums of weight
at most 16 (76 types, all of height 1); a computer search extends the list
to weight 21, which the authors present as conjectural since the
implementation is not formally verified (pp. 1--2, Remark 4.1 on p. 14,
Conjecture 4.5 on pp. 16--17). The recursion rests on
[[christie_et_al_2020_classifying_minimal_vanishing_sums_roots_unity/proposition_2_3|Proposition 2.3]]
(p. 3): split along powers of its top prime $p$, a sum of square-free order
vanishes exactly when its $p$ subsidiary sums have equal values, and three
listed conditions then decide minimality.  The type and parity bookkeeping
expose how larger relations are assembled from prime cycles and smaller
vanishing sums.

The classification concerns nonnegative vanishing sums with
multiplicity.  A signed \(\{-1,0,1\}\) relation is such a sum once each term
\(-\omega\) is read as the root of unity \(-\omega\) (the paper's parity counts
these signs, p. 5; Table 1 records it as the counts of odd-order and
even-order terms, and the corpus observes that the two counts agree after
a rotation to square-free order); its
vanishing proper sub-relations are then exactly the vanishing proper
sub-sums, so the two minimality notions agree.


Read status: claims checked for Lemma 2.1, Proposition 2.3, Definition 2.4,
Theorem 3.3 and Conjecture 4.5, read clause by clause on the page images of
the edition named above, with the rows of Table 1 counted; the proof of
Theorem 3.3 (pp. 10--13) read for structure, its cases not re-derived.
Nothing here is independently reviewed. Result pages:
[[christie_et_al_2020_classifying_minimal_vanishing_sums_roots_unity/proposition_2_3|proposition_2_3]]
and
[[christie_et_al_2020_classifying_minimal_vanishing_sums_roots_unity/theorem_3_3|theorem_3_3]].

**Results.**

- [[christie_et_al_2020_classifying_minimal_vanishing_sums_roots_unity/proposition_2_3|Proposition 2.3]]
  (p. 3), with Lemma 2.1: the top-prime splitting criterion for vanishing and
  minimal vanishing.
- [[christie_et_al_2020_classifying_minimal_vanishing_sums_roots_unity/theorem_3_3|Theorem 3.3]]
  (p. 8) and Table 1 (pp. 8--10): the 76 types of minimal vanishing sums of
  weight at most 16, all of height 1.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context only, not a consumed result. Two leads work with
vanishing sums that have no vanishing proper subsum. The
[[../wiki/research/g2_divergence/exact_factorization_l393/leads/wave_minima_sunit_count/_index|wave_minima_sunit_count lead]]
writes runs of anchor hops as nondegenerate signed vanishing sums of
S-units and counts them through the unit-equation bound of
[[../wiki/theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]],
and the
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/character_one_bit_ceiling/_index|character_one_bit_ceiling lead]]
records that a primitive vanishing sum of $m\ge3$ unit powers modulo
$\Delta$ has no consequence a multiplicative character can read. A minimal
vanishing sum of $m$ roots of unity, divided by minus one of its terms, is a
nondegenerate solution in roots of unity of an $(m-1)$-term unit equation,
the torsion case of the solutions L611 counts, and this paper describes
those solutions exactly at low weight: the splitting test of
[[christie_et_al_2020_classifying_minimal_vanishing_sums_roots_unity/proposition_2_3|Proposition 2.3]]
and the 76 types of weight at most 16 of
[[christie_et_al_2020_classifying_minimal_vanishing_sums_roots_unity/theorem_3_3|Theorem 3.3]].
It supplies nothing for the leads as they stand. The terms of the first are
powers of 2 and 3 times orbit values, of infinite multiplicative order, so
roots of unity enter only as the signs $\pm1$; the second works modulo
$\Delta$, where a vanishing sum of unit powers need not come from a
vanishing sum of complex roots of unity. No claim or lead cites the paper.
