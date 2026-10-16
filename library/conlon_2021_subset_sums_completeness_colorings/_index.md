---
name: conlon_2021_subset_sums_completeness_colorings
title: "Conlon–Fox–Pham (2021): Subset sums, completeness and colorings"
desc: |
  A general method for forcing long intervals into subset sums: the sparsest
  r-Ramsey complete sequence has order r log^2 n terms up to n, with sharp
  results on density completeness, monochromatic sums, sets avoiding a subset
  sum and long progressions in subset sums. Context for sums of distinct
  numbers 2^a 3^b, such as those of the cycle equation.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:21:15Z
updated: 2026-10-15T23:40:39Z
---

# Conlon–Fox–Pham (2021): Subset sums, completeness and colorings

[[_index|..]]

[[conlon_2021_subset_sums_completeness_colorings/conlon_2021_subset_sums_completeness_colorings.pdf|conlon_2021_subset_sums_completeness_colorings.pdf]]: ...

[[conlon_2021_subset_sums_completeness_colorings/theorem_1_1|theorem_1_1]]: For every r at least 2 there is an r-Ramsey complete sequence with at most
C r log² n terms up to n, and no sequence with at most c r log² n terms up
to every large n is r-Ramsey complete.

***

David Conlon, Jacob Fox, Huy Tuan Pham, Subset sums, completeness and colorings.
arXiv preprint (2021). arXiv:2104.14766.

The paper develops one framework for forcing a long interval into the set of
subset sums of an integer set: split the set into parts, split each part again
so that subset sums of one piece are dense modulo elements of the other, get
density in a long interval, then combine parts. Theorem 1.1 determines the
sparsest r-Ramsey complete sequence up to a constant, giving one with |A cap
[n]| at most C r log^2 n and showing none with at most c r log^2 n works,
thereby solving the two Burr-Erdos prize problems; Theorem 1.2
finds such subsequences inside complete polynomial sequences, and Theorems 1.3
and 1.4 do the analogous sharp job for the new notion of epsilon-density
completeness. Theorem 1.5 confirms the Alon-Erdos conjecture that the least
number of colors preventing n from being a monochromatic sum is of order
n^{1/3}(n/phi(n))/((log n)^{1/3}(log log n)^{2/3}), Theorem 1.6 extends it to a
target m in [n, binom(n,2)], and Theorem 1.7 determines the Erdos-Graham
extremal function for subsets of [n] avoiding subset sum m exactly for
Cn log n <= m <= n^2/(12(log n)^2) and asymptotically for larger m up to
binom(n+1,2). Theorem 1.9 proves that a subset A of [n] with |A| at least
C sqrt(n) has a homogeneous progression of length n in its subset sums, a
common strengthening of Szemeredi-Vu and Freiman-Sarkozy.

The retained folder-name PDF is arXiv:2104.14766v1, stamped 30 April 2021, 75
pages, the only version on the arXiv listing on 17 September 2026; no journal
version was located (arXiv listing and Crossref, 17 September 2026), so the
paper is cited as a preprint. Read status: claims checked for Theorem 1.1 and
the compactness remark that follows it, read clause by clause on p. 3 in the
text layer and on the rendered page; the proof was not read. Theorem 1.2 and the
paragraph introducing it were read clause by clause on the page image of p. 4
(claims checked; the proof was not read). The statements of Theorems 1.3 to 1.9
listed below were checked against the text layer, those of Theorems 1.6 and 1.7
also on the page image of p. 7; their proofs were not read. Result page:
[[conlon_2021_subset_sums_completeness_colorings/theorem_1_1|theorem_1_1]].
The arXiv record (https://arxiv.org/abs/2104.14766, read 2026-10-02) names the
Creative Commons Attribution 4.0 license.

Source: <https://arxiv.org/abs/2104.14766>.

**Results.**

- Theorem 1.1 (p. 3): There is a constant C such that for every integer r >= 2
  there is an r-Ramsey complete sequence A with |A cap [n]| <= C r log^2 n for
  all n; and there is a constant c > 0 such that no sequence A with |A cap [n]|
  <= c r log^2 n for all sufficiently large n is r-Ramsey complete.
- Theorem 1.2 (p. 4): For every r >= 2, every complete polynomial sequence
  (P(m)) of degree k contains an r-Ramsey complete subsequence with |A cap [n]|
  at most C(k) r log^2 n for all n.
- Theorems 1.3 and 1.4: For the new notion of epsilon-completeness, any
  epsilon-complete sequence satisfies a_n = O(f_n) for the natural comparison
  sequence, and every complete polynomial sequence contains an epsilon-complete
  subsequence attaining that optimal sparsity; the paper omits the details of
  the proof of Theorem 1.4 and only indicates how it combines the proofs of
  Theorems 1.2 and 1.3.
- Theorem 1.5: The minimum number of colors f(n) for coloring the integers
  below n so n is not a monochromatic sum of distinct integers is of order
  n^{1/3}(n/phi(n))/((log n)^{1/3}(log log n)^{2/3}), confirming a conjecture of
  Alon and Erdos.
- Theorem 1.7: The maximum size g(n,m) of a subset of [n] with no subset sum
  equal to m equals floor(n/snd(m)) + snd(m) - 2 for Cn log n <= m <= n^2/(12
  (log n)^2), and the maximum of that with (1+o(1))sqrt(2m) in the higher range.
- Theorem 1.9: There is C with: any A contained in [n] with |A| at least C
  sqrt(n) has subset sums containing a homogeneous arithmetic progression of
  length n, strengthening both Szemeredi-Vu and Freiman-Sarkozy.

## Bears on

**Bears on.** Indirect: context for the sums of the
[[../wiki/theory/g0_cycles/L2_cycle_equation_admissibility/_index|cycle equation (L2)]],
not a consumed result. L2 writes a cycle's element as rho_n/(2^n - 3^k), with
rho_n a sum of distinct products 3^(k-i) 2^(q_i). The paper's introduction
(Section 1.1) recalls Birch's theorem that for coprime p, q >= 2 every large
integer is a sum of distinct numbers p^i q^j, the theorem the library's
[[cassels_1960_representation_integers_as_sums_distinct_summands/_index|Cassels (1960)]]
and [[fang_2017_quantitative_form_erdos_birch_theorem/_index|Fang–Chen (2017)]]
cards treat; it also notes that the powers of 2 alone are entirely complete,
which already settles the case p = 2, q = 3. What the paper could supply is its
method for forcing long intervals into subset sums under coloring and density
restrictions, with Theorem 1.1 its sharpest instance. Its theorems concern
constructed sparse sequences, polynomial sequences and dense sets, not the
numbers 2^a 3^b, and it says nothing about the cycle equation's sums, in which
each power 3^(k-i) occurs once against strictly increasing powers of 2 and the
total must be divisible by 2^n - 3^k; it gives no constraint on cycles. No
claim or lead cites it.
