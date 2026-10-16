---
name: moreira_2017_monochromatic_sums_products
title: "Moreira (2017): Monochromatic sums and products in N"
desc: |
  Every finite coloring of the natural numbers has a monochromatic triple x,
  x+y, xy, with a wide class of nonlinear Ramsey patterns, through topological
  dynamics of the non-amenable semigroup of affine maps x -> ax + b of N. A
  possible technique for the affine branch maps of Collatz-type systems and
  the amenability questions around class-transposition groups.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T15:35:15Z
---

# Moreira (2017): Monochromatic sums and products in N

[[_index|..]]

[[moreira_2017_monochromatic_sums_products/corollary_1_5|corollary_1_5]]: Every finite coloring of the natural numbers has infinitely many pairs x, y
with x, xy and x+y of one color, deduced from a general theorem on
polynomial Ramsey families.

[[moreira_2017_monochromatic_sums_products/corollary_1_7|corollary_1_7]]: Moreira's partition-regular quadratic equations: if nonzero integers c_1,
..., c_k sum to zero, every finite coloring of the natural numbers has
pairwise distinct a_0, ..., a_k of one color with c_1a_1^2 + ... +
c_ka_k^2 = a_0.

[[moreira_2017_monochromatic_sums_products/question_1_3|question_1_3]]: The paper's Question 1.3 asks whether every finite coloring of the natural
numbers has x, y with x, y, x+y and xy all of one color, and leaves it open.

[[moreira_2017_monochromatic_sums_products/theorem_1_4|theorem_1_4]]: Moreira's main theorem: for finite families of maps that are polynomial with
zero constant term in their last variable, every finite coloring of the
natural numbers has one color holding a product x_0...x_s together with the
shifted partial products x_0...x_j + f(x_{j+1},...,x_i).

***

Moreira, J., Monochromatic sums and products in $\mathbb{N}$. Ann. of Math. (2)
185 (2017), no. 3, 1069-1090. doi:10.4007/annals.2017.185.3.10.

Corollary 1.5 proves that for any finite coloring of N there are infinitely
many pairs x, y with {x, xy, x+y} monochromatic, answering affirmatively the
long-standing question whether {x+y, xy} is a Ramsey family, a weaker form of
Question 1.3 (p. 2), which the paper says Hindman and Graham studied at least
as early as 1979. This is deduced from Theorem 1.4, a far more general
statement: given finite families F_i (1 <= i <= s) of functions N^i -> Z
that are polynomial with zero constant term in the last variable, every
finite coloring of N has a color class containing, for infinitely many
(s+1)-tuples x_0, ..., x_s, the product x_0x_1...x_s together with all
x_0...x_j + f(x_{j+1},...,x_i) for 0 <= j < i <= s and f in F_{i-j}. The
proof runs through a new correspondence principle (Theorem 3.2, p. 5)
transferring the combinatorial problem into topological dynamics; the paper
notes that the methods of the author's earlier work with Bergelson on
infinite fields do not apply directly in N, the chief obstacle being that the
semigroup of affine transformations of N is not amenable (p. 2). The
polynomial van der Waerden theorem of Bergelson and Leibman (Theorem 4.1,
p. 8) is used as an ingredient, and Section 5 (pp. 12-13) gives a short
combinatorial proof of Corollary 1.5 independent of the rest of the paper. As
corollaries the paper obtains partition regularity of new equations such as
x^2 - y^2 = z (Corollary 1.8) and x^2 + 2y^2 - 3z^2 = w (a case of
Corollary 1.7), and Section 7 extends Theorem 1.4 to large ideal domains
(Theorem 7.5, p. 16).

The copy read for this card is arXiv:1605.01469v1, stamped 5 May 2016, 17
pages, the only arXiv version; the journal version, Ann. of Math. (2) 185
(2017), no. 3, 1069-1090, DOI 10.4007/annals.2017.185.3.10 (Crossref, 17
September 2026), was not compared, and the pages cited here are v1's. Read
status: claims checked for the results with pages below, read clause by
clause on the page images of pp. 1-3 and 12-16; no proof was checked step by
step.

Source: <https://arxiv.org/abs/1605.01469v1>. The arXiv record names arXiv's
non-exclusive distribution license (arXiv:1605.01469), every other right
reserved.

**Results.** Labels and pages are those of arXiv v1.

- [[moreira_2017_monochromatic_sums_products/theorem_1_4|Theorem 1.4]] (p. 2, restated p. 13; proved on p. 6 from
  Theorems 3.1 and 3.2, with Theorem 3.1 proved pp. 8-12): for s in N and
  finite families F_i of maps N^i -> Z, each polynomial with constant term 0
  in its last variable, every finite coloring of N has a color C and
  infinitely many x_0, ..., x_s with x_0...x_s and every
  x_0...x_j + f(x_{j+1},...,x_i), 0 <= j < i <= s, f in F_{i-j}, in C.
- [[moreira_2017_monochromatic_sums_products/corollary_1_5|Corollary 1.5]] (p. 2; elementary proof pp. 12-13): for
  any finite coloring of N there exist infinitely many x, y in N with
  {x, xy, x+y} monochromatic.
- [[moreira_2017_monochromatic_sums_products/question_1_3|Question 1.3]] (p. 2): is the family {x, y, x+y, xy}
  Ramsey? Left open.
- [[moreira_2017_monochromatic_sums_products/corollary_1_7|Corollary 1.7]] (p. 3; proof pp. 14-15): for nonzero
  integers c_1, ..., c_k with c_1 + ... + c_k = 0, every finite coloring of N
  has pairwise distinct a_0, ..., a_k of one color with
  c_1a_1^2 + ... + c_ka_k^2 = a_0; Corollary 1.8 (p. 3) is the case
  a^2 - b^2 = c.
- Correspondence principle (Theorem 3.2, p. 5; proof pp. 6-8): a topological
  system of the semigroup of maps x -> ax + b, with a dense set of additively
  minimal points and open injective maps, in which a nonempty intersection of
  images of the open sets attached to a color class forces a nonempty
  intersection of the corresponding images of the class in N.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Indirect: a possible technique for the affine branch maps of
Collatz-type systems and the amenability questions around class-transposition
groups. The paper's obstacle is that the semigroup of affine maps
x -> ax + b of N is not amenable (p. 2), and its correspondence principle
(Theorem 3.2, p. 5) works without an invariant mean: a compact system on which
that semigroup acts by open injective maps, with a dense set of additively
minimal points, transfers intersections of images of open sets back to images
of color classes in N. The shortcut map acts by affine branches with rational
coefficients, and
[[applegate_lagarias_2006_semigroup/_index|Applegate–Lagarias (2006)]]
characterize the semigroup of the ratios n/T(n) of those branches. On
[[group_theory|the group-theory shelf]]'s side, the
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/ambient_class_transposition_sandwich/_index|class-transposition sandwich lead]]
sets the amenable affine shadow Z[1/6] semidirect Z^2 below Kohl's
CT_{2,3}(Z), and the
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/gt_tarski_side/_index|gt_tarski_side lead]]
asks whether Kohl's three-involution group G_T is amenable or paradoxical.
The paper's maps have coefficients a in N and b in Z, so its correspondence
principle does not cover the shortcut map's branches x/2 and (3x + 1)/2 as
stated, and it treats colorings and Ramsey patterns, not invariant means,
Collatz orbits or class transpositions. The source is context and a possible
technique, not a consumed result. No claim or lead cites the source.
