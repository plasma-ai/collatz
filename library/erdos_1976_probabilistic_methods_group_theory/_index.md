---
name: erdos_1976_probabilistic_methods_group_theory
title: "Erdős–Hall (1976): Probabilistic methods in group theory, II"
desc: |
  For almost all choices of k elements of a finite abelian group of order n,
  every element has between (1 - eta) 2^k/n and (1 + eta) 2^k/n subset-sum
  representations once k >= (log n/log 2)(1 + o(1)), with no condition on the
  group. Context at one remove for the residue equidistribution of orbit sums
  modulo 3^n in stochastic models of the Collatz map.
tags: []
sources: []
license: unstated
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T18:25:18Z
---

# Erdős–Hall (1976): Probabilistic methods in group theory, II

[[_index|..]]

[[erdos_1976_probabilistic_methods_group_theory/lemma_1|lemma_1]]: Watson's lemma, printed by Erdős and Hall: in a finite abelian group of
order n, at most n^{m-s} choices of g_1,...,g_m satisfy N <= 2^m given
distinct equations with coefficients 0 or 1, where s = (log N)/(log 2).

[[erdos_1976_probabilistic_methods_group_theory/theorem_p174|theorem_p174]]: Erdős and Hall's theorem that in a finite abelian group of order n, for
fixed eta > 0 and almost all choices of g_1,...,g_k, every element has
between (1 - eta) 2^k/n and (1 + eta) 2^k/n representations as a 0-1
combination, provided k >= (log n/log 2)(1 + O(log log log n/log log n)).

***

P. Erdős, R. R. Hall: Probabilistic methods in group theory, II., Houston J.
Math. 2 (1976) no. 2, 173--180 (MR 58 #10791; Zentralblatt 336.20041). No notice
is printed in the file (p. 173 prints the header "HOUSTON JOURNAL OF
MATHEMATICS, Volume 2, No. 2, 1976." and pp. 173--174 and 179--180 carry no
copyright or license line); the hosting archive's site footer speaks for the
site, not the paper (https://users.renyi.hu/~p_erdos/, read 2026-10-02, prints
"(C) 2005-2007 All rights reserved. All material on this site is for scientifics
purposes only."); the journal's site pages (https://www.math.uh.edu/~hjm/, read
2026-10-02) state no copyright, license or terms, and the article has no DOI, so
no Crossref license is recorded; the term is unstated.

Erdős and Hall study a question raised by Erdős and Rényi: choosing k elements
g_1,...,g_k at random from a finite abelian group G of order n, how evenly are
the 2^k subset sums epsilon_1 g_1 + ... + epsilon_k g_k (each epsilon_i in
{0,1}) distributed over G? Their main theorem shows that for any fixed eta > 0
and almost all choices of the k elements, the number of representations R(g)
satisfies (1 - eta) 2^k / n < R(g) < (1 + eta) 2^k / n for every g in G,
provided k is at least (log n / log 2)(1 + O(log log log n / log log n)); the
result also holds with eta tending to 0 as long as log(1/eta) = O(log n / log
log n). This removes, with no condition on G, the factor 2 in front of log n in
the Erdős–Rényi condition, which the partial results of Miech, Hall and
Hall–Sudbery reduced only under conditions on the group structure, and so
refutes the Erdős–Rényi conjecture, which the paper recalls (p. 174) as saying
that without such conditions the factor 2 could not be reduced (the 1965 paper
states it with no mention of the group structure); the authors note the
result is sharp except for the O-terms, which depend on a bound for max R(g)
in their Lemma 3. The method is probabilistic: Lemma 1, contributed by G. L.
Watson, bounds the number of choices of g_1,...,g_m satisfying N given 0-1
linear equations, and the argument combines it with conditional-probability
estimates for the events
that particular subset sums coincide. Its eight pages (each read on the page
image) hold the Introduction, the Theorem, Lemmas 1--5, the proof and six
references.

Source: <https://users.renyi.hu/~p_erdos/1976-34.pdf>.

Read status: claims checked for the Theorem (p. 174), its comparison with
the Erdős--Rényi condition (p. 174) and Lemma 1 (pp. 174--175), read clause
by clause on the page images; the proofs of Lemma 1 and of the Theorem
followed. Nothing here is independently reviewed. Result pages:
[[erdos_1976_probabilistic_methods_group_theory/theorem_p174|theorem_p174]]
and
[[erdos_1976_probabilistic_methods_group_theory/lemma_1|lemma_1]].

**Results.**

- [[erdos_1976_probabilistic_methods_group_theory/theorem_p174|Theorem]]
  (p. 174): for fixed $\eta>0$ and almost all choices of $g_1,\ldots,g_k$ in
  a finite abelian group of order $n$, $(1-\eta)2^k/n<R(g)<(1+\eta)2^k/n$
  for every $g$, provided
  $k\ge(\log n/\log2)(1+O(\log\log\log n/\log\log n))$; also with
  $\eta\to0$ when $\log(1/\eta)=O(\log n/\log\log n)$. It removes the
  factor $2$ in front of $\log n$ in the Erdős--Rényi condition
  $k\log2\ge2\log n+2\log(1/\eta)+\phi(n)$.
- [[erdos_1976_probabilistic_methods_group_theory/lemma_1|Lemma 1]]
  (pp. 174--175), credited to G. L. Watson: $N\le2^m$ distinct equations
  with coefficients $0$ or $1$ in $g_1,\ldots,g_m$ have at most $n^{m-s}$
  common solutions, $s=(\log N)/(\log2)$.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** The
[[erdos_1976_probabilistic_methods_group_theory/theorem_p174|Theorem]] is a
near-uniformity law for random 0-1 sums in a finite abelian group: about
$\log_2 n$ summands, chosen independently and uniformly (pp. 173 and 177),
give every element of a group of order $n$ close to its average share $2^k/n$
of the $2^k$ subset sums. Near-uniform distribution of a random sum in a
finite group is the shape of the fine-scale mixing that
[[tao_2019_almost_all_orbits/_index|Tao (2019)]] proves for the Syracuse
random variable in $\mathbb Z/3^n\mathbb Z$
([[tao_2019_almost_all_orbits/proposition_1_14|Proposition 1.14]]), the sum
of the terms $3^{n-j}2^{-a_{[j,n]}}$ with exponents built from independent
geometric variables. There the summands are fixed powers of $2$ and $3$ with
random exponents, not uniform group elements, and the Theorem says nothing
about any particular choice of summands, so it supplies no bound for Collatz
orbits. It is context at one remove for stochastic models of orbit sums
modulo $3^n$, not a consumed result; no claim uses it.
