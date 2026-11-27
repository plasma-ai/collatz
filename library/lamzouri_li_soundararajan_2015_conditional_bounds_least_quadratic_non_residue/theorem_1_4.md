---
name: lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/theorem_1_4
title: "Theorem 1.4: the least prime in a coset of a subgroup of (Z/qZ)^*"
desc: |
  On GRH, for q >= 20000 and a subgroup H of (Z/qZ)^* of index h > 1, the
  least prime p in a given coset aH satisfies p <= 10^9 or
  p <= ((h-1) log q + 3(h+1) + (5/2)(log log q)^2)^2. Claims checked;
  proof read only for the hypothesis it uses.
tags: []
sources: []
created: 2026-11-25T06:50:42Z
updated: 2026-11-25T06:50:42Z
---

# Theorem 1.4: the least prime in a coset of a subgroup of (Z/qZ)^*

[[lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/_index|Source digest]]

***

## Statement

**Theorem 1.4** (p. 3). Assume GRH. Let $q\ge20000$, let $H$ be a subgroup
of $G=(\mathbb Z/q\mathbb Z)^*$ of index $h=[G:H]>1$, and let $p$ be the
least prime in a given coset $aH$. Then either $p\le10^9$ or

$$
p\le\Bigl((h-1)\log q+3(h+1)+\tfrac52(\log\log q)^2\Bigr)^2,
$$

with natural logarithms. So $p$ is at most the larger of the two bounds.
The paper adds that the proof gives more precise estimates (p. 3).

## Proof pointer and use

**Read status: claims checked; proof not verified.** The statement was
checked clause by clause on the page image of arXiv v3, p. 3, and is the
same, on the same page, in v1. The proof (§ 4, pp. 13–16) writes the
weighted prime-power count of the coset up to $X$ through the orthogonality
relation over the $h$ characters trivial on $H$, bounds the principal term
from below and the $h-1$ others in absolute value, and compares the
resulting lower bound with the upper bound that holds when no prime up to
$X$ lies in the coset, so that only higher prime powers count. It was read only
for the hypothesis it uses: Lemmas 2.1 and 2.4 on the Riemann hypothesis
for $\zeta$, Lemmas 2.2 and 2.3 on GRH for the primitive character inducing
each nonprincipal character, and the unconditional Lemma 3.1. The
[[lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/_index|source digest]]
records why the statement holds without assumption, a reading that is the
corpus's own and not independently reviewed.

[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|L568's import-triviality frontier]]
takes from it, with $H=\langle2\rangle$ mod $D$, the fill-in ceiling of its
row 3: every coset holds a prime below the ceiling, which fills cosets in
and bounds no coset minimum from below.
