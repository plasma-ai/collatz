---
name: martin_reiner_2004_cyclotomic_simplicial_matroids
title: "Martin–Reiner (2004): Cyclotomic and simplicial matroids"
desc: |
  The matroid of the n-th roots of unity over Q is dual to a direct sum of
  copies of the simplicial matroid of a join of point sets, one set per prime
  dividing n; corollaries count its bases and, for two primes, its
  independent sets. Context for the rational relation spaces that L526's
  small-order strata sieve classifies at d = 6, 18 and 28.
tags: []
sources: []
license: reserved
created: 2026-09-18T02:43:17Z
updated: 2026-10-08T16:43:12Z
---

# Martin–Reiner (2004): Cyclotomic and simplicial matroids

[[_index|..]]

[[martin_reiner_2004_cyclotomic_simplicial_matroids/corollary_2|corollary_2]]: For n = p_1^{m_1}⋯p_r^{m_r} the number of subsets of the n-th roots of unity
that are Q-bases of the cyclotomic field is at most the product of
p_i^{∏_{j≠i}(p_j−1)}, raised to the power p_1^{m_1−1}⋯p_r^{m_r−1}, with
equality exactly when n = 2^a p^b q^c.

[[martin_reiner_2004_cyclotomic_simplicial_matroids/corollary_9|corollary_9]]: For n = p_1^{m_1}p_2^{m_2} with distinct primes p_1, p_2, the polynomial
counting Q-linearly independent subsets I of the n-th roots of unity by
y^{φ(n)−|I|} is the (p_1^{m_1−1}p_2^{m_2−1})-th power of an explicit
coefficient of a logarithmic exponential generating function.

[[martin_reiner_2004_cyclotomic_simplicial_matroids/theorem_1|theorem_1]]: Martin and Reiner's main theorem: for n = p_1^{m_1}⋯p_r^{m_r} with distinct
primes p_i and positive m_i, the matroid of the n-th roots of unity over Q is
dual to the direct sum of p_1^{m_1−1}⋯p_r^{m_r−1} copies of the simplicial
matroid of the join of r discrete vertex sets of sizes p_1, …, p_r.

***

Jeremy L. Martin, Victor Reiner, "Cyclotomic and simplicial matroids," Israel
J. Math. 150 (2005), 229-240. https://doi.org/10.1007/BF02762381
Preprint: arXiv:math/0402206 (2004).

**Edition read.** The copy read for this card, whole, is the arXiv preprint
PDF (9 pages, printed pp. 1--9), which carries the stamp
"arXiv:math/0402206v1 [math.CO] 12 Feb 2004" and prints no notice; the arXiv
abstract page's license link points to arXiv's assumed license of 1991--2003
(http://arxiv.org/licenses/assumed-1991-2003/, from
https://arxiv.org/abs/math/0402206v1, read 2026-10-02), every other right
reserved.

## Research digest

The paper identifies the rational linear-dependence matroid of the \(n\)-th
roots of unity with the dual of a direct sum of \(n/(p_1\cdots p_r)\) copies of
a natural simplicial matroid determined by the distinct primes
\(p_1,\ldots,p_r\) dividing \(n\) (Theorem 1, p. 2).  With results of Bolker
and Adin this bounds the number of subsets of the \(n\)-th roots of unity that
are \(\mathbb Q\)-bases of \(\mathbb Q(\zeta_n)\), with equality exactly when
\(n=2^ap^bq^c\) (Corollary 2, p. 3).  When \(n\) has two distinct prime
factors \(p_1,p_2\) that simplicial matroid is the graphic matroid of the
complete bipartite graph \(K_{p_1,p_2}\), so the roots-of-unity matroid is
cographic (Remark 6, p. 5); in that case the paper also derives a generating
function for the independent root subsets (Corollary 9, p. 7).

Result pages:
[[martin_reiner_2004_cyclotomic_simplicial_matroids/theorem_1|Theorem 1]]
(p. 2, with Remarks 5 and 6),
[[martin_reiner_2004_cyclotomic_simplicial_matroids/corollary_2|Corollary 2]]
(p. 3) and
[[martin_reiner_2004_cyclotomic_simplicial_matroids/corollary_9|Corollary 9]]
(p. 7).  Labels and pages are those of the arXiv preprint.  Read status: claims
checked for these statements, read clause by clause on the page images of the
preprint; their proofs were read for structure only.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.**
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/_index|L526's small-order strata sieve]]
meets the degenerate branch of its transfer skeleton as a vanishing sum of
d-th roots of unity, and names the classification of Mann,
[[conway_jones_1976_trigonometric_diophantine_equations_vanishing_sums_roots_unity/_index|Conway–Jones]]
and Dvornicich–Zannier as the skeleton of its repair; its probe at d = 6, 18
and 28 finds each exact rational relation space equal to the span of the
signed prime polygons it contains.
[[martin_reiner_2004_cyclotomic_simplicial_matroids/theorem_1|Theorem 1]]
describes the space of rational linear relations among the n-th roots of
unity for every n at once: the minimal relations are the circuits of the
cyclotomic matroid, which the theorem identifies through duality with
complements of hyperplanes of a direct sum of simplicial matroids (minimal
edge cuts of K_{p_1,p_2} when n has two distinct prime factors), and its
proof writes the relation space for square-free n as the image of the last
coboundary of the join complex. The paper could supply a structural account
of that relation space beside the probe's finite check; it is context and a
possible technique, not a consumed result. It treats relations with
arbitrary rational coefficients, and it addresses neither the
word-realizability layer nor the characteristic-0 lift the route still owes.
