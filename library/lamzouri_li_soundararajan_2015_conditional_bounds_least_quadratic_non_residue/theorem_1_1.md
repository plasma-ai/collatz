---
name: lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/theorem_1_1
title: "Theorem 1.1: the least prime outside a proper subgroup of (Z/qZ)^*"
desc: |
  On GRH, for q >= 3000 and a proper subgroup H of (Z/qZ)^*, the least
  prime l with l not dividing q and l not in H satisfies
  l <= (log q + B(q))^2, with B(q) explicit in log log q, omega(q) and the
  primes dividing q. Part (1) claims checked; proof read only for the
  hypothesis it uses.
tags: []
sources: []
created: 2026-11-25T06:50:42Z
updated: 2026-11-25T06:50:42Z
---

# Theorem 1.1: the least prime outside a proper subgroup of (Z/qZ)^*

[[lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/_index|Source digest]]

***

## Statement

**Theorem 1.1** (p. 2). Assume GRH. Let $q\ge3000$ be an integer, let $H$
be a proper subgroup of $G=(\mathbb Z/q\mathbb Z)^*$, and let $\omega(q)$
be the number of distinct prime factors of $q$. Logarithms are natural.

1. Put
   $A(q)=\max\bigl(0,\ 2\log\log q-\tfrac85-\sum_{p\mid q}\tfrac{\log p}{p-1}\bigr)$
   and
   $B(q)=\max\bigl(0,\ 2\log\log q+3+2\omega(q)\tfrac{(\log\log q)^2}{\log q}-2A(q)\bigr)$.
   The least prime $\ell$ with $\ell\nmid q$ and $\ell\notin H$ satisfies
   $\ell\le(\log q+B(q))^2$.
2. If no prime below $(\log q)^2$ divides $q$, some prime
   $\ell\le(\log q)^2$ lies outside $H$.

The corpus consumes part (1). The paper notes (p. 2) that $B(q)$ is zero
when $q$ is large and has few small prime factors, and that
$B(q)=o(\log\log q)$.

## Proof pointer and use

**Read status: claims checked for part (1); proof not verified.** Part (1)
was checked clause by clause on the page image of arXiv v3, p. 2, and is
the same, on the same page, in v1; part (2) was read but is not consumed.
The proof (§ 3, pp. 10–12) assumes that every prime $\ell\nmid q$ up to $X$
lies in $H$, takes a nonprincipal character $\chi$ trivial on $H$, and
compares a lower bound for the real part of
$\sum_{n\le X}\Lambda(n)\chi(n)\log(X/n)$ with an upper bound obtained
through the primitive character inducing $\chi$. It was read only for the
hypothesis it uses: Lemmas 2.1 and 2.4 on the Riemann hypothesis for
$\zeta$, Lemmas 2.2 and 2.3 on GRH for that primitive character, and the
unconditional Lemma 3.1. The
[[lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/_index|source digest]]
records why the statement holds without assumption, a reading that is the
corpus's own and not independently reviewed.

[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|L568's import-triviality frontier]]
applies part (1) to a proper subgroup containing $\langle2\rangle$ mod $D$
for the existence onset $(\log D+B(D))^2$ of its row 3, and
[[lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/corollary_1_1|Corollary 1.1]]
is its case of the quadratic residues modulo a prime.
