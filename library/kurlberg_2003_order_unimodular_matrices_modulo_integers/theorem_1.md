---
name: kurlberg_2003_order_unimodular_matrices_modulo_integers/theorem_1
title: "Theorem 1: on GRH the order of b modulo N is >> N^(1-eps) for almost all N"
desc: |
  For an integer b != 0, +-1 and on GRH (the Riemann hypothesis for the
  Dedekind zeta function of every number field), the integers N with
  ord_N(b) >> N^(1-eps) have density one. Claims checked; proof not
  verified.
tags: []
sources: []
created: 2026-11-25T06:50:42Z
updated: 2026-11-25T06:50:42Z
---

# Theorem 1: on GRH the order of b modulo N is >> N^(1-eps) for almost all N

[[kurlberg_2003_order_unimodular_matrices_modulo_integers/_index|Source digest]]

***

## Statement

**Theorem 1** (p. 2). Let $b\ne0,\pm1$ be an integer, and assume GRH in the
sense of § 2.1: every nontrivial zero of the Dedekind zeta function of every
number field lies on $\operatorname{Re}s=1/2$. Then the number of $N\le x$
with $\operatorname{ord}_N(b)\ll N^{1-\varepsilon}$ is $o(x)$; that is, the
integers $N$ with $\operatorname{ord}_N(b)\gg N^{1-\varepsilon}$ have
density one.

The statement leaves implicit the quantifier on $\varepsilon$ and the
implied constants, and the condition that $N$ be prime to $b$; read for
each fixed $\varepsilon>0$, it bounds the order below on a density-one set
of moduli and says nothing about any prescribed sparse sequence of moduli.

## Proof pointer and use

**Read status: claims checked; proof not verified.** The statement was
checked on the page image of arXiv v1, p. 2. § 4 (pp. 9–11) proves
Theorems 1 and 3 together and writes out only Theorem 3. Its plan bounds
$\operatorname{ord}_N(b)$ below through the Carmichael function and the
orders modulo the prime factors of $N$, so it needs, for almost all primes
$p$, a lower bound of the form $\operatorname{ord}_p(b)\ge p/\log p$. For
Theorem 3 that input is Theorem 2; for Theorem 1 the paper does not name
it, and the reading that it is the Erdős–Murty result reported in § 1,
under GRH, is the corpus's own.

[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|L568's periodic-conductor order import]]
records it as an almost-all statement under a hypothesis that includes the
Riemann hypothesis for Kummer fields not abelian over $\mathbb Q$, which
the Riemann hypothesis for Dirichlet $L$-functions does not supply (the
corpus's reading, not independently reviewed).
