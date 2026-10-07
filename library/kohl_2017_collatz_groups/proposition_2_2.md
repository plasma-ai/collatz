---
name: kohl_2017_collatz_groups/proposition_2_2
title: "Proposition 2.2: G_T is transitive on N_0 exactly when Collatz holds"
desc: |
  With a = τ_{0(2),1(2)}, b = τ_{1(2),2(4)}, c = τ_{1(4),2(6)}, the group
  G_T = ⟨a, b, c⟩ < CT(Z) acts transitively on N_0 if and only if the
  Collatz conjecture holds; Proposition 1.2 b (page 1), proved as
  Proposition 2.2 (pages 2–3) through the shortcut map T and the maps f,
  r, s.
tags: []
sources: []
created: 2026-09-09T18:08:05Z
updated: 2026-10-07T07:08:38Z
---

# Proposition 2.2: G_T is transitive on N_0 exactly when Collatz holds

[[kohl_2017_collatz_groups/_index|Source digest]]

***

## Statement

Setting (page 1). r(m) is the residue class r + mZ, 0 ≤ r < m; for
disjoint residue classes r_1(m_1) and r_2(m_2), the class transposition
τ_{r_1(m_1), r_2(m_2)} interchanges r_1 + km_1 and r_2 + km_2 for each
integer k and fixes all other points (Definition 1.1); permutations act
on the right, n^g, and words act left to right.
The Collatz conjecture is stated for C(n) = n/2 on 0(2), 3n + 1 on 1(2):
iterating C on any positive integer yields 1 after finitely many steps.

**Proposition 2.2** (page 2). Let a := τ_{0(2),1(2)}, b := τ_{1(2),2(4)}
and c := τ_{1(4),2(6)}. Then the group G_T := ⟨a, b, c⟩ < CT(Z) acts
transitively on N_0 if and only if the Collatz conjecture holds.

This is Proposition 1.2 b (page 1); Proposition 1.2 a and Proposition 2.1
give the companion statement for G_C = ⟨τ_{1(2),4(6)}, τ_{1(3),2(6)},
τ_{2(3),4(6)}⟩ on N ∖ 0(6). Both groups lie in CT_{{2,3}}(Z) (page 1).

## Proof and use

**Read status: claims checked; proof not verified.** The statement and
the proof's displayed maps were read on the page images of pages 2–3.
The proof (pages 2–3) introduces the shortcut map T (n/2 on 0(2),
(3n + 1)/2 on 1(2)), the map f : Z → Z given on n mod 4 by the words
n^{ac} = (3n + 4)/2 on 0(4), n^c = (3n + 1)/2 on 1(4), n^b = n/2 on 2(4),
n^{aba} = (n − 3)/2 on 3(4), and r : Z → Z, n ↦ 2n − 2 on 0(3) ∪ 2(3),
2n − 1 on 1(3); then rf and Tr coincide on Z ∖ 0(6), rf² = T²r, and a
interchanges the image of r with its complement, which gives transitivity
from the conjecture. For the converse, s : Z → Z, n ↦ (n + 2)/2 on 0(2),
(n + 1)/2 on 1(2), is a right inverse of r with n^s = n^{as} for all n,
and six residue-class identities show {n^{bs}, n^{cs}} ⊆ {n^s, n^{sT}} ∪
T^{-1}(n^s) for all n ∈ N_0 (n^{bs} = n^s on 0(4), n^{bs} = n^{sT} on
2(4), n^{bsT} = n^s on 1(2); n^{cs} = n^s on 3(4) ∪ 0(6) ∪ 4(6),
n^{cs} = n^{sT} on 1(4), n^{csT} = n^s on 2(6)). None of this was
checked here.

In the corpus,
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/signed_schreier_geometry/_index|L526's signed_schreier_geometry lead]]
and its
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/signed_schreier_geometry/orbit_component_theorem|orbit_component_theorem page]]
take this equivalence (which the lead's page calls Kohl's theorem)
together with the maps r, s and f, extend the residue mechanism to a
bijection between G_T-orbits on Z and undirected T-components, and
replay the identities by machine; the lead's evidence, not this card,
checks them.
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/gt_tarski_side/_index|gt_tarski_side]]
and
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/schreier_spectral_measure/_index|schreier_spectral_measure]]
use the three generators as involutions. Cautions: the print's
equivalence concerns the orbit of N_0 = {0, 1, 2, …}, with the conjecture
for positive integers; G_T acts on all of Z, and the statements about
negative orbits and cycle components are the corpus's; the print gives
no independent-claim value to G_T beyond the equivalence.
