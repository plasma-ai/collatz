---
name: ramsey_graham_2006_permutation_extension_planar_quasi_independent_subsets_roots_unity
title: "Ramsey–Graham (2006): Permutation and extension for planar quasi-independent subsets of the roots of unity"
desc: |
  Characterizes the permutations of the n-th roots of unity that preserve
  their quasi-independent or independent subsets in the plane, and bounds the
  largest quasi-independent subset as a prime factor of n is enlarged; a
  possible technique for the signed vanishing sums of roots of unity at
  L526's small-order strata sieve.
tags: []
sources: []
license: reserved
created: 2026-09-18T02:43:17Z
updated: 2026-10-08T16:43:12Z
---

# Ramsey–Graham (2006): Permutation and extension for planar quasi-independent subsets of the roots of unity

[[_index|..]]

[[ramsey_graham_2006_permutation_extension_planar_quasi_independent_subsets_roots_unity/corollary_2_1_3|corollary_2_1_3]]: The Empty Floor criterion, which Ramsey and Graham quote: for square-free
n >= 2 written as Z_n = Z_{p_j} x H, a set E in Z_n missing some coset of H
is (quasi-)independent if and only if its intersection with every coset of
H is.

[[ramsey_graham_2006_permutation_extension_planar_quasi_independent_subsets_roots_unity/corollary_2_1_4|corollary_2_1_4]]: Ramsey and Graham's corollary that for square-free n > 1 and a prime q not
dividing n, the largest quasi-independent set of nq-th roots of unity has
at least q - 1 times as many elements as that of the n-th roots of unity.

[[ramsey_graham_2006_permutation_extension_planar_quasi_independent_subsets_roots_unity/theorem_1_2_1|theorem_1_2_1]]: Ramsey and Graham's theorem that for odd square-free n = p_1 ... p_K, a
product of permutations of the prime factors Z_{p_j} preserves both the
quasi-independent and the independent subsets of the n-th roots of unity,
and every permutation of Z_n preserving either class is such a product.

[[ramsey_graham_2006_permutation_extension_planar_quasi_independent_subsets_roots_unity/theorem_1_2_2|theorem_1_2_2]]: Ramsey and Graham's theorem that if n = p_1 ... p_K with p_1 < ... < p_K,
m = n/p_s and q is a prime exceeding p_s that is not among p_{s+1}, ...,
p_K, then Psi(qm) >= Psi(n) + (q - p_s)Psi(m), and an excess Delta of
Psi(n) over phi(n), or over (p_s - 1)Psi(m), carries over to qm.

[[ramsey_graham_2006_permutation_extension_planar_quasi_independent_subsets_roots_unity/theorem_3_1_2|theorem_3_1_2]]: Ramsey and Graham's general permutation theorem for every n >= 2: three
explicit types of permutations of Z_n, built from coset-respecting maps of
the prime-power factors, a Z_2 rule and the cosets of the subgroup of
order rad(n), preserve the quasi-independent and the independent sets; a
fourth type, permutations of that subgroup, preserves them exactly when it
does so on the subgroup; and every permutation preserving them is a product
of permutations of the four types.

[[ramsey_graham_2006_permutation_extension_planar_quasi_independent_subsets_roots_unity/theorem_4_1_1|theorem_4_1_1]]: Ramsey and Graham's extension theorem: for square-free n > 1, m = n/p_s
and a prime q as in Theorem 1.2.2, a quasi-independent E in Z_n = Z_{p_s} x
Z_m stays quasi-independent in Z_{qm} = Z_q x Z_m after adding, in each
coset k + Z_m with p_s <= k < q, a quasi-independent set of maximum size
Psi(m).

***

L. Thomas Ramsey, Colin C. Graham, "Permutation and extension for planar quasi-independent subsets of the roots of unity," arXiv:math/0606546 (2006).

**Copy read.** The copy read for this card is the arXiv preprint
[arXiv:math/0606546v1](https://arxiv.org/abs/math/0606546v1), submitted 21 June
2006; its date line and running heads print November 23, 2018, a date later than
the submission. The arXiv record carries no license field, so arXiv's assumed
license applies (arXiv:math/0606546), every other right reserved.

## Research digest

The paper works with the $n$-th roots of unity $T_n$, identified with $Z_n$
and with the product of its prime-order factors, and with quasi-independence
and independence as subsets of the additive group $\mathbb C$ (p. 2).
$\Psi(n)$ is the size of the largest quasi-independent subset of $T_n$
(p. 1).

For odd square-free $n=\prod p_j$, the products of permutations of the
factors $Z_{p_j}$ preserve both the quasi-independent and the independent
sets, and every permutation of $Z_n$ preserving either class is such a
product (Theorem 1.2.1, p. 3). Theorem 3.1.2 (p. 8) is the version for every
$n\ge2$, with permutation types adapted to prime powers, to the factor $2$,
and to the cosets of $Z_{\tilde n}$, $\tilde n=\prod p_j$; Corollary 3.1.4
(pp. 8-9) extends the description to permutations of all roots of unity
fixing $1$. This gives a large symmetry group for normalizing finite
configurations.

The Empty Floor criterion (Corollary 2.1.3, p. 4), which the paper cites to a
reference left unresolved in the print ("[?, Cor. 2.11]"), reduces
(quasi-)independence of a set missing one coset of $H$ in
$Z_n=Z_{p_j}\times H$ to its intersections with the cosets of $H$.
Corollary 2.1.4 (p. 4) derives $\Psi(nq)\ge(q-1)\Psi(n)$ for square-free
$n>1$ and a prime $q\nmid n$. The extension theorem (Theorem 4.1.1,
pp. 13-14) keeps a quasi-independent set when the prime factor $p_s$ of a
square-free $n>1$ is replaced by a larger prime $q\nmid n$ and the new
cosets are filled with maximum quasi-independent sets; with it the paper
proves parts (2) and (3) of the monotonicity Theorem 1.2.2 (p. 3), whose
part (1), $\Psi(qm)\ge\Psi(n)+(q-p_s)\Psi(m)$ with $m=n/p_s$, is referred
to the authors' Planar Sidonicity paper ([4, Lemma 7.1], the case $s=K=3$).
Section 4.3 (pp. 15-17) applies these to show $\Psi(n)\ge\phi(n)+4$ for
odd $n>1$ with at least three odd prime factors (Proposition 4.3.1) and
$\Psi(pqr)\ge\phi(pqr)+5$ for odd primes $p<q<r$ with $5<q$
(Corollary 4.3.2(2)), and records that it is not known whether
$\Psi(n)-\phi(n)$ is unbounded (p. 17).

**Read status.** Claims checked: Theorems 1.2.1, 1.2.2, 3.1.2 and 4.1.1 and
Corollaries 2.1.3 and 2.1.4 were read clause by clause on the printed pages.
The proofs (pp. 4-15) were read but not checked step by step; Corollary 2.1.3
and Theorem 1.2.2(1) have no proof in the paper.

**Results.**
[[ramsey_graham_2006_permutation_extension_planar_quasi_independent_subsets_roots_unity/theorem_1_2_1|Theorem 1.2.1]] (p. 3);
[[ramsey_graham_2006_permutation_extension_planar_quasi_independent_subsets_roots_unity/theorem_1_2_2|Theorem 1.2.2]] (p. 3);
[[ramsey_graham_2006_permutation_extension_planar_quasi_independent_subsets_roots_unity/corollary_2_1_3|Corollary 2.1.3]] (p. 4);
[[ramsey_graham_2006_permutation_extension_planar_quasi_independent_subsets_roots_unity/corollary_2_1_4|Corollary 2.1.4]] (p. 4);
[[ramsey_graham_2006_permutation_extension_planar_quasi_independent_subsets_roots_unity/theorem_3_1_2|Theorem 3.1.2]] (p. 8, with Corollary 3.1.4);
[[ramsey_graham_2006_permutation_extension_planar_quasi_independent_subsets_roots_unity/theorem_4_1_1|Theorem 4.1.1]] (pp. 13-14).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A possible technique, not a consumed result, for sub-problem
(a) of
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/_index|the small-order strata sieve]]
on [[../wiki/theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
A set of roots of unity is quasi-independent when no sum over it with
coefficients in $\{0,\pm1\}$, not all zero, vanishes; the paper is motivated
by whether the set of all roots of unity is a Sidon set, which by Pisier's
theorem means proportional quasi-independence (p. 1). The route's degenerate
branch, $\Phi_d\mid R_d\ne0$, is a vanishing sum of $d$-th roots of unity, and
its recorded witness $R_6=(T-1)(T^3+1)$ has coefficients in $\{0,\pm1\}$. The
route repairs that branch with the classification of such sums into signed
prime polygons due to Mann, to
[[conway_jones_1976_trigonometric_diophantine_equations_vanishing_sums_roots_unity/_index|Conway and Jones]]
and to Dvornicich and Zannier, and its probe checks 106,854 residual supports
at $d\in\{6,18,28\}$. This paper offers two tools for such an enumeration.
[[ramsey_graham_2006_permutation_extension_planar_quasi_independent_subsets_roots_unity/theorem_3_1_2|Theorem 3.1.2]]
(every $n\ge2$) and
[[ramsey_graham_2006_permutation_extension_planar_quasi_independent_subsets_roots_unity/theorem_1_2_1|Theorem 1.2.1]]
(odd square-free $n$) list the permutations of $Z_n$ that carry
quasi-independent sets to quasi-independent sets and independent sets to
independent sets, so supports could be grouped for those two properties; the
[[ramsey_graham_2006_permutation_extension_planar_quasi_independent_subsets_roots_unity/corollary_2_1_3|Empty Floor criterion]]
checks a set that misses a whole coset coset by coset, for square-free $n$
only, and of the route's orders only $d=6$ is square-free. The route's own
test, whether a support's rational relations are spanned by the signed prime
polygons it contains, is not a property these theorems address.
The paper decomposes no given vanishing sum into polygons and says nothing
about which polygon combinations closure words realize or about the
characteristic-zero lift the route leaves open; the companion
[[ramsey_graham_2006_planar_sidonicity_quasi_independence_multiplicative_subgroups_roots_unity/_index|Planar Sidonicity paper]]
carries the relation-space results nearer to the route. No claim or lead
cites the source.
