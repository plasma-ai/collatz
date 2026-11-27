---
name: kohl_2011_cycle_structure_products_two_class_transpositions
title: "Kohl (2011): on the cycle structure of products of two class transpositions"
desc: |
  Kohl's five-page preprint (2009, revised 2011 on the author's page), read as
  the author's PDF (term unstated). The 18 intersection types of the four
  residue classes of two class transpositions and, by computation with RCWA
  for moduli at most 6, the 88 cases of order and cycle type among the 2415
  products; among them (0(2),1(6))·(1(4),2(6)), of infinite order with finite
  cycles of every length, and (0(2),1(2))·(1(2),2(6)), with no finite cycle.
  Claims checked; the computations not reproduced.
tags: []
sources: []
license: unstated
created: 2026-10-07T02:02:46Z
updated: 2026-11-25T05:30:46Z
---

# Kohl (2011): on the cycle structure of products of two class transpositions

[[_index|..]]

***

## Source and access

Stefan Kohl, *On the cycle structure of products of two class transpositions*,
preprint, five pages. The author's publication list
(https://stefan-kohl.github.io/publications_kohl.html, read 2026-10-07) lists it
as a preprint of 2009, revised 2011, with no venue; the file's metadata date is
2012-03-18 and its references cite RCWA version 3.0.4 of 2011, so the folder is
named for the revision year. The copy read was
`kohl_2011_cycle_structure_products_two_class_transpositions.pdf`, fetched from
the author's page (`https://stefan-kohl.github.io/preprints/cycles.pdf`) on
2026-10-07. Terms: the file prints no copyright or license notice and the
author's page named none when read on 2026-10-07, so the term is `unstated`. The
preprint writes a class transposition as (r_1(m_1), r_2(m_2)) where the corpus
writes τ_{r_1(m_1),r_2(m_2)}, and σ for the product of two of them; since the
two factors are involutions, the product in either order has the same cycle
type.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Section 1 (page 1) fixes the definitions (Definition 1.1: r(m) = r + mZ; the
class transposition of two disjoint residue classes r_1(m_1), r_2(m_2), with
0 ≤ r_i < m_i, interchanges r_1 + km_1 with r_2 + km_2 for every k and fixes
the rest, so every class transposition fixes N_0 setwise; CT(Z) is the simple
group they generate, citing
[[kohl_2010_residue_class_simple_group/_index|Kohl 2010]]) and states the
plan: the behavior of a product of two class transpositions depends on how
its four residue classes intersect, there are 18 essentially different
intersection patterns, and they are far from determining the cycle
structure, since restricting the moduli to at most 6 already gives 88
cases. Section 2 (pages 1–2) defines the intersection type as a 4-tuple over
{0, 1, 2, 3, 4} (equal, contains, contained in, disjoint, intersect in a
third class) for the four cross pairs of classes, reduces the 625 tuples to
175 orbit representatives under the Klein four-group acting on the entries,
rules out the contradictory and equivalent ones in five steps, and lists the
18 that remain with diagrams.

Section 3 (pages 3–5) reports a computation with the GAP package RCWA: 21
residue classes have modulus at most 6, 69 unordered pairs of them are
disjoint, so there are C(70, 2) = 2415 unordered pairs of class transpositions
with such moduli, a class transposition paired with itself included (the 69
pairs of the (0,3,3,0) row), and their products fall into 88 cases, tabulated
by intersection type, order of σ, cycle type (the set of cycle lengths, where
the union of the finite cycles of each length is a union of finitely many
residue classes, together with the number of fixed points coming from
non-identity affine pieces), the number of pairs, and one example in
lexicographic order; the author expects more cases for larger moduli. Two rows
the corpus uses, read on the page images: type (1,3,3,4), order ∞, cycle type
(N, 0), 28 pairs, example (0(2), 1(6)) · (1(4), 2(6)) (page 4), a product of
infinite order whose cycles are all finite, with every positive integer
occurring as a cycle length and no fixed points of the stated kind; and type
(0,3,3,1), order ∞, cycle type ({∞}, 0), 2 pairs, example (0(2), 1(2)) ·
(1(2), 2(6)) (page 3), a product with no finite cycle at all. The same table
has finite orders up to 60 and mixed types such as ({1, 2, 3, ∞}, 2).

**Read status: claims checked; the computations not reproduced.** The
definitions, the reduction to 18 types and the two table rows named above
were read clause by clause on the page images; the table is the
author's RCWA computation and is not reproduced here, except that the lead
below checks both example rows on finite windows, which proves nothing about the
infinite cycle structure, and that
[[../wiki/research/models_computation/ct_finite_orbits/evidence/_index|the
two-generator evidence]] checks its census of the pairs with moduli at most six
against the table's count of pairs with an infinite cycle in each type. The
table's rows for products with an infinite cycle, 23 rows of seven intersection
types covering 283 pairs, were also read on the page images (pages 3–5). The
converter's reading copy omitted page 2's figure of the 18 types and misaligned
thirteen table rows, five of them losing their example; the PDF governed the
table.

**Bears on.**
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|The
ct_cycle_finiteness_fence lead takes the two example rows as its witnesses that
both answers to Kourovka 21.74 (b) and (c) occur among products of two class
transpositions, so that (b) is not the torsion problem and (c) has
yes-instances; its prior-art check pinned this preprint's reference and carded
it here]].
[[../wiki/research/models_computation/threshold_boundary_resolved_l141/leads/tame_wild_dichotomy/_index|L141's
tame_wild_dichotomy lead rests the existence half of its note, an element of
infinite order with only finite cycles, on the (1,3,3,4) row read here]].
[[../wiki/research/models_computation/ct_finite_orbits/two_generators|The
two-generator finite-orbit argument]] uses these intersection types and examples
to compare an arithmetic decision procedure with the table. Its proof is
self-contained; the table comparison is a finite consistency check, not an
assumed classification theorem.
