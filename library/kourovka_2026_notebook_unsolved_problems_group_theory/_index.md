---
name: kourovka_2026_notebook_unsolved_problems_group_theory
title: "Kourovka Notebook (2026): unsolved problems in group theory, 21st issue"
desc: |
  Khukhro and Mazurov (eds.), *Unsolved Problems in Group Theory. The Kourovka
  Notebook*, No. 21, 2026, read as arXiv:1401.0300v47 and read at the same
  entries in v48 to v50, with 17.57 and 19.45 in v52.
  Kohl's entries read: 17.57 to 17.61, 18.47
  (open), 18.48 (marked solved), 19.45, 21.73, 21.74 (partitions and finite
  cycles in CT(Z), open) and 21.75 (marked solved); the corpus consumes
  21.74 with the definitions of class transpositions (17.57) and rcwa
  permutations (17.59). Claims checked; front matter read for the citation.
tags: []
sources: []
license: reserved
created: 2026-10-07T00:43:40Z
updated: 2026-12-24T22:55:17Z
---

# Kourovka Notebook (2026): unsolved problems in group theory, 21st issue

[[_index|..]]

[[kourovka_2026_notebook_unsolved_problems_group_theory/problem_19_45|problem_19_45]]: Kohl asks if the first 43 points in one orbit and the absence
of a nontrivial invariant union at the least common multiple
force transitivity on the nonnegative integers.

[[kourovka_2026_notebook_unsolved_problems_group_theory/problem_21_74|problem_21_74]]: Kohl's problem 21.74 (21st issue, 2026, open and unchanged in v47 to
v50): is it algorithmically
decidable whether a given element of the class-transposition group CT(Z)
(a) permutes a nontrivial partition of Z into residue classes, (b) has only
finite cycles, (c) has no finite cycles? Stated with the definitions of
17.57 and 17.59 and the caveat that the print does not say the partition in
(a) is finite. Claims checked; a problem, so no proof.

***

## Source and access

E. I. Khukhro and V. D. Mazurov, editors, *Unsolved Problems in Group Theory.
The Kourovka Notebook*, No. 21, Sobolev Institute of Mathematics, Russian
Academy of Sciences, Siberian Branch, Novosibirsk, 2026. The copy read is the
arXiv version [arXiv:1401.0300v47](https://arxiv.org/abs/1401.0300v47)
[math.GR], dated 30 September 2026, fetched from
https://arxiv.org/pdf/1401.0300v47 with its arXiv record, TeX source
(`21tkt.tex` with the class file `kt.cls`) and rendered HTML. The copy read was
`kourovka_2026_notebook_unsolved_problems_group_theory.pdf` (1,476,249 bytes),
317 pages whose printed page numbers equal the file pages. No canonical reading
copy was made: the converter's TeX pass does not accept the notebook's class
file, and the entries below were read on the page images and in the TeX source.
The notebook's later arXiv versions,
[v48](https://arxiv.org/abs/1401.0300v48) of 6 October 2026,
[v49](https://arxiv.org/abs/1401.0300v49) of 20 October 2026 and
[v50](https://arxiv.org/abs/1401.0300v50) of 2 November 2026, the current
version when its arXiv record was read on 2026-11-25, are not held. Their TeX
sources were compared by machine with v47's at the ten entries read below:
apart from whitespace they agree there, except in the solution footnotes of
18.48 and 21.75, described below. The v50 PDF (319 pages, its printed page
numbers equal to the file pages) was read at pages 130 and 190, which carry
18.47, 18.48, 21.74 and 21.75, and at its title page. The v50 record
names the same arXiv license as v47's. The preface
(page 4) describes the issue as the 21st, with 150 new problems, comments on
problems from earlier issues solved since the 2022 edition, and an archive of
solved problems. The arXiv record (https://arxiv.org/abs/1401.0300v47, read
2026-10-06) names arXiv's non-exclusive distribution license, every other right
reserved, so the term is `reserved`; the second page prints the editors'
copyright notice. The card's folder is named for the notebook, the work every
consumer cites, rather than for its editors, whom the citation names.

The [v52 edition](https://arxiv.org/abs/1401.0300v52) dated 14 December
2026 gives the definition of a class transposition in
[17.57](https://arxiv.org/pdf/1401.0300v52#page=118) and Kohl’s
[19.45](https://arxiv.org/pdf/1401.0300v52#page=149).
These two entries were read for the transitivity question. No
copy of this edition is held.

## Digest and reading status

The notebook is a problem collection, not a paper: an entry is a question
posed by a named contributor, sometimes with a short comment, and a solved
problem carries a star and a footnote naming the solution. This card reads
ten entries, all contributed by S. Kohl, from three issues, and, in v50's TeX
source only, Bardakov and Iskra's 21.8; L977 and the ct_cycle_finiteness_fence
lead consume 21.74 with the definitions of 17.57 and 17.59, the lead names
18.47 and 18.48 (the latter through Iskra's arXiv:2610.01793, which its
prior-art check lists as v50's answer to 18.48), and no page consumes the rest.

**17th issue (2010), page 118.** 17.57 defines, for integers 0 ≤ r < m, the
residue class r(m) = {r + km : k ∈ Z}, and for disjoint classes r1(m1) and
r2(m2) the class transposition τ_{r1(m1),r2(m2)}, the involution that
interchanges r1 + km1 with r2 + km2 for every integer k and fixes everything
else; it records that the group CT(Z) generated by all class transpositions is
simple, citing Math. Z. 264 (2010), and asks whether Out(CT(Z)) is the group
of order two generated by conjugation with n ↦ −n − 1. 17.58 asks whether
CT(Z) has subgroups of intermediate word growth. 17.59 defines a permutation
of Z to be residue-class-wise affine when, for some positive integer m, its
restrictions to the residue classes modulo m are all affine, and asks whether
CT(Z) is the group of all residue-class-wise affine permutations of Z that fix
the nonnegative integers setwise. 17.60 defines, for a set P of odd primes,
CT_P(Z) as the subgroup of CT(Z) generated by the class transpositions
interchanging residue classes whose moduli have only prime factors in
P ∪ {2}, records that these groups are simple, citing the same paper, and
asks whether they are pairwise nonisomorphic. 17.61 records that CT_P(Z) is
finitely generated iff P is finite and that CT_∅(Z) is isomorphic to the
finitely presented (first) Higman–Thompson group, attributed to J. P.
McDermott via Remark 1.4 of Kohl, J. Group Theory 20 (2017), and asks whether
CT_P(Z) is always finitely presented for finite P. The prime 2 is always
admitted in this notation, so the corpus's CT_{2,3}(Z) is the notebook's
CT_{{3}}(Z); the bridge is recorded on
[[kohl_2010_residue_class_simple_group/_index|the Kohl 2010 card]].

**18th issue (2014), page 131.** 18.47 asks whether it is algorithmically
decidable whether a group generated by three given class transpositions (a)
has only finite orbits on Z, or (b) acts transitively on the nonnegative
integers in its support, and names as a difficult case the group generated by
τ_{1(2),4(6)}, τ_{1(3),2(6)} and τ_{2(3),4(6)}, which acts transitively on
N ∖ 0(6) iff the 3n+1 conjecture holds. This three-generator group is exactly
the G_C of [[kohl_2017_collatz_groups/_index|Kohl 2017]] (Proposition 1.2 a,
proved as Proposition 2.1, pages 1–2), not that paper's G_T, whose generators
are τ_{0(2),1(2)}, τ_{1(2),2(4)} and τ_{1(4),2(6)}. The question is tracked at
[[../wiki/problems/class_transposition_groups/kourovka_18_47_three_class_transpositions/_index|its
problem page]]; it carries no star, no comment and no answer in v47 to v50.
18.48, marked solved, asked whether only finitely many integers occur as
orders of products of two class transpositions; the footnote answers yes,
citing a 2026 preprint of A. Iskra, in v47 by a copy on the notebook's site
and in v48 to v50 by its arXiv posting, arXiv:2610.01793, carded at
[[iskra_2026_finite_orders_products_two_class_transpositions_divide_840/_index|Iskra's
card on finite orders]], whose
[[iskra_2026_finite_orders_products_two_class_transpositions_divide_840/theorem_7_1|Theorem
7.1]] shows that every finite order of such a product divides 840. In v50 both
entries stand on page 130.

**19th issue (2018), page 149 in v52.**
[[kourovka_2026_notebook_unsolved_problems_group_theory/problem_19_45|19.45]]
asks for transitivity on the nonnegative integers from two tests on
three class transpositions. The first checks for invariant unions at
the least common multiple of their moduli. The second checks whether
one orbit contains 0 through 42.

**21st issue (2026), pages 187–188.** 21.73 asks whether the conjugacy
problem in CT(Z) is algorithmically decidable. 21.74, carded on
[[kourovka_2026_notebook_unsolved_problems_group_theory/problem_21_74|its
own page]], asks whether it is algorithmically decidable whether a given
element g of CT(Z) (a) permutes a nontrivial partition of Z into residue
classes, (b) has only finite cycles, or (c) has no finite cycles; it carries
no star, no comment and no answer in v47 to v50. 21.75, marked solved, asked
whether for two distinct sets P1, P2 of odd primes neither containing the
other the group generated by CT_{P1}(Z) and CT_{P2}(Z) is a proper subgroup of
CT_{P1 ∪ P2}(Z); the footnote answers no, equality holds, citing a 2026
preprint of A. L. Iskra, in v47 by a copy on the notebook's site and in v48 to
v50 by its arXiv posting, arXiv:2610.04274, carded at
[[iskra_2026_groups_class_transpositions_prescribed_prime_divisors_moduli/_index|Iskra's
card on CT_P(Z)]] with its
[[iskra_2026_groups_class_transpositions_prescribed_prime_divisors_moduli/theorem_5_2|Theorem
5.2]], and a simplified solution by S. Kohl posted on the notebook's site (not
read). In v50, 21.74 and 21.75 stand on page 190.

**Read status: claims checked** for entries 17.57, 17.58, 17.59, 17.60 and
17.61 (page 118), 18.47 and 18.48 with its solved mark (page 131), 21.73
(page 187) and 21.74 and 21.75 with its solved mark (page 188), each read
clause by clause on the page images of the copy and in the TeX source
(`21tkt.tex`, lines 9911–9951, 10900–10922 and 14462–14494). The title page,
editors' page, contents and preface (pages 1–4) were read for the
bibliographic data. In v50, 18.47 and 18.48 (page 130) and 21.74 and 21.75
(page 190) were read clause by clause on the page images and in the TeX
source, and 21.8 (page 179), Bardakov and Iskra's question whether for k > 3
the class transpositions τ_{r1(j),r2(j)} with 2 ≤ j ≤ k generate a group
isomorphic to the symmetric group of degree lcm(2, …, k), marked solved, and
the index of names at Iskra were read in the TeX source only. Nothing else of the 317
pages of v47 or the 319 of v50 was read; the archive of solved problems and
the index of names were not inspected beyond locating these entries. Iskra's
two arXiv preprints are carded on their own cards; Kohl's simplified solution
of 21.75 and the other solution preprints were not read; and a problem entry
carries no proof, so no proof grade applies.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

**Bears on.**
[[../wiki/theory/models_computation/L977_ct_cycle_finiteness_undecidable/_index|L977
answers 21.74 (b) and (c) in the negative with the definitions of 17.57, for
elements given as words in class transpositions]].
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|The
ct_cycle_finiteness_fence lead, closed by L977, took 21.74 (b) and (c) as its
target and read the definitions of 17.57 and 17.59; its prior-art check read
the notebook's arXiv versions 48 to 50 for a comment on 21.74 and found the
entry unchanged]]. The same lead names 18.47 as the three-generator cousin of
the two-involution question its route would have decided, and 18.48 in its
prior-art check, which lists Iskra's arXiv:2610.01793 as v50's answer to 18.48,
beside Bardakov and Iskra's preprints and Pan's (arXiv:2604.12553), which v50
cites as the answer to 21.8.
[[../wiki/problems/class_transposition_groups/kourovka_18_47_three_class_transpositions/_index|The
18.47 problem page]] and
[[../wiki/problems/class_transposition_groups/kourovka_21_74_ct_decidability/_index|the
21.74 problem page]] take from this card that their problems are open in v50
and that 18.48 and 21.75 beside them are marked solved.
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|The
hardness_frontier_register]] carries the bijective-fence row, its row (iv),
that records L977 and consumes nothing from this card; it has no row for
21.73 or 18.47. A
prospective hook, consumed by no page yet:
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/ambient_class_transposition_sandwich/_index|L526's
ambient_class_transposition_sandwich lead]] places G_T in CT_{2,3}(Z) through
Kohl's 2010 and 2017 papers directly and cites neither 17.60 nor 17.61;
it names 18.47 only through that question's problem page.
