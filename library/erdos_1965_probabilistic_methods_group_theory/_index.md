---
name: erdos_1965_probabilistic_methods_group_theory
title: "Erdős–Rényi (1965): Probabilistic methods in group theory"
desc: |
  About log_2 n + log_2 log_2 n independent uniform elements of an abelian
  group of order n make every element a subset sum with high probability,
  and about 2 log_2 n make the subset-sum counts nearly equal, by a
  second-moment count. A possible technique for the equidistribution of
  Syracuse-type sums mod 3^n behind Tao's 2019 theorem.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T17:47:53Z
---

# Erdős–Rényi (1965): Probabilistic methods in group theory

[[_index|..]]

[[erdos_1965_probabilistic_methods_group_theory/conjecture_p129|conjecture_p129]]: Erdős and Rényi's conjecture, stated without proof in the introduction,
that the factor 2 multiplying log n in their Theorem 1 cannot be replaced
by any smaller number.

[[erdos_1965_probabilistic_methods_group_theory/lemma_p130|lemma_p130]]: Erdős and Rényi's lemma that for k independent uniform elements of an
abelian group of order n the expected sum over the group of the squared
deviations of the subset-sum counts from 2^k/n equals 2^k(1 - 1/n).

[[erdos_1965_probabilistic_methods_group_theory/remark_p137|remark_p137]]: Erdős and Rényi's remark that their Theorems 1 and 2 remain valid in any
group of order n when V_k(b) counts the products of the random elements
taken with strictly increasing indices, and that counting all orderings
makes the group's structure relevant.

[[erdos_1965_probabilistic_methods_group_theory/theorem_1|theorem_1]]: Erdős and Rényi's theorem that if k is at least (2 log n + 2 log(1/eps) +
log(1/delta))/log 2, then k independent uniform elements of an abelian
group of order n give every group element between (1-eps)2^k/n and
(1+eps)2^k/n subset-sum representations with probability greater than
1 - delta.

[[erdos_1965_probabilistic_methods_group_theory/theorem_2|theorem_2]]: Erdős and Rényi's theorem that for any delta > 0, if k is at least
(log n + 2 log(1/delta) + log(log n/log 2))/log 2 + 5, then k independent
uniform elements of an abelian group of order n represent every group
element as a subset sum with probability greater than 1 - delta.

***

P. Erdős, A. Rényi: Probabilistic methods in group theory, J. Analyse Math. 14
(1965), 127--138 (MR 34 #2690; Zentralblatt 247.20045). The copy read for this
card is the hosting archive's scan, and the archive's site footer speaks for the
site, not the paper (https://users.renyi.hu/~p_erdos/, read 2026-10-02, prints
"(C) 2005-2007 All rights reserved. All material on this site is for scientifics
purposes only."); the publisher's article page was not read, and the Crossref
record for DOI 10.1007/bf02806383
(https://api.crossref.org/works/10.1007/bf02806383, read 2026-10-02) lists only
the publisher's text-and-data-mining terms entry (http://www.springer.com/tdm)
and no Creative Commons license, every other right reserved.

Erdős and Rényi apply the probabilistic method to finite groups, asking how many
random elements a_1,...,a_k of an abelian group G_n of order n are needed so
that every b in G_n is a subset sum sum eps_i a_i with eps_i in {0,1}. Theorem 2
(pp. 132--133) shows that k >= (log n + 2 log(1/delta) + log(log n/log 2))/log
2 + 5 gives probability greater than 1 - delta that every element is
representable, matching the trivial requirement k >= log n/log 2 up to a log log
n term; the introduction states this as k >= (log n + log log n + omega_n)/log 2
with omega_n tending to infinity arbitrarily slowly. Theorem 1 (pp. 131--132) is
the stronger equidistribution statement: if k >= (2 log n + 2 log(1/eps) +
log(1/delta))/log 2 then with probability greater than 1 - delta the number
V_k(b) of representations of every b lies between (1-eps)2^k/n and (1+eps)2^k/n.
The method is a second-moment computation, the Lemma (1.3) evaluating D_k^2 =
E(sum_b (V_k(b) - 2^k/n)^2) = 2^k(1 - 1/n), combined with Markov's inequality
and a smoothing step in which a few further random elements are added; the
authors credit the dispersion idea to Turán and Linnik. Section 2 computes the
third moment, notes that higher moments are harder to compute, and states that
both theorems carry over to non-abelian groups when only ordered products
a_{i_1}...a_{i_r} with increasing indices are counted. The elements are
chosen independently and uniformly, with repetition allowed. The introduction
(p. 129) conjectures, without proof, that the factor 2 of log n in Theorem 1
cannot be replaced by a smaller number.

Source: <https://users.renyi.hu/~p_erdos/1965-15.pdf>.

**Results.**

- [[erdos_1965_probabilistic_methods_group_theory/theorem_1|Theorem 1]] (pp. 131--132): if
  k >= (2 log n + 2 log(1/eps) + log(1/delta))/log 2, then with probability
  greater than 1 - delta every b in the abelian group G_n has V_k(b) within
  eps 2^k/n of 2^k/n; with the existence form stated on p. 132.
- [[erdos_1965_probabilistic_methods_group_theory/theorem_2|Theorem 2]] (pp. 132--133): for any delta > 0, if
  k >= (log n + 2 log(1/delta) + log(log n/log 2))/log 2 + 5, then with
  probability greater than 1 - delta every b in G_n has V_k(b) > 0.
- [[erdos_1965_probabilistic_methods_group_theory/lemma_p130|Lemma]] (p. 130, formula (1.3)): the expected sum over
  G_n of (V_k(b) - 2^k/n)^2 equals 2^k(1 - 1/n).
- [[erdos_1965_probabilistic_methods_group_theory/conjecture_p129|Conjecture]] (p. 129): the factor 2 of log n in
  Theorem 1 cannot be replaced by a smaller number.
- [[erdos_1965_probabilistic_methods_group_theory/remark_p137|Remark]] (p. 137): Theorems 1 and 2 hold in any group of
  order n when V_k(b) counts products with strictly increasing indices;
  counting all orderings makes the group's structure relevant.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A possible technique, not a consumed result, for the
equidistribution of Syracuse-type sums modulo powers of 3.
[[tao_2019_almost_all_orbits/_index|Tao (2019)]] proves his
almost-bounded-values theorem through fine-scale equidistribution mod 3^n of
the Syracuse random variables, the offsets sum_{j=1}^n 3^{n-j} 2^{-a_{[j,n]}}
with independent geometric exponents a_i
([[tao_2019_almost_all_orbits/proposition_1_17|Proposition 1.17]]), and the
corpus holds that input as an abstract character-sum import whose class
matching
[[../wiki/research/g2_divergence/b2/tao_consumption_map_l434/doors/character_sum_import/_index|the character_sum_import door]]
keeps open. The second-moment count of the
[[erdos_1965_probabilistic_methods_group_theory/lemma_p130|Lemma]], with
[[erdos_1965_probabilistic_methods_group_theory/theorem_1|Theorem 1]], is the
simplest form of that question for random sums in a finite abelian group: the
subset sums of k independent uniform elements of a group of order n spread
almost evenly once k is about 2 log_2 n. The hypotheses do not transfer: the
Syracuse summands are powers of 2 weighted by powers of 3, neither independent
nor uniform on Z/3^nZ, and Tao's route goes through characteristic-function
decay instead. The paper says nothing about Collatz sums, and no lead or claim
consumes it.
