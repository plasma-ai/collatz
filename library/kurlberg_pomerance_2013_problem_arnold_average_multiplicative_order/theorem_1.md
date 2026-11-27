---
name: kurlberg_pomerance_2013_problem_arnold_average_multiplicative_order/theorem_1
title: "Theorem 1: the average multiplicative order of g modulo n <= x"
desc: |
  Under the Riemann hypothesis for the Dedekind zeta functions of the Kummer
  fields Q(e^(2 pi i/n), g^(1/n)), n > 1, T_g(x) = (x/log x) exp((B log log x
  / log log log x)(1 + o(1))) as x tends to infinity, uniformly for
  1 < |g| <= log x, with B = 0.3453720641...; the upper bound holds
  unconditionally. Claims checked; proof not verified.
tags: []
sources: []
created: 2026-11-25T06:50:42Z
updated: 2026-11-25T06:50:42Z
---

# Theorem 1: the average multiplicative order of g modulo n <= x

[[kurlberg_pomerance_2013_problem_arnold_average_multiplicative_order/_index|Source digest]]

***

## Statement

Use the source card's notation: $\ell_g(n)$ is the order of $g$ modulo $n$
and $T_g(x)=\frac1x\sum_{n\le x,\,(n,g)=1}\ell_g(n)$. Let

$$
B=e^{-\gamma}\prod_p\Bigl(1-\frac1{(p-1)^2(p+1)}\Bigr)=0.3453720641\ldots,
$$

the product over primes and $\gamma$ Euler's constant (display (1), p. 2).

**Theorem 1** (p. 2). Assume the Riemann hypothesis for the Dedekind zeta
function of $\mathbb Q(e^{2\pi i/n},g^{1/n})$ for every $n>1$ (the
hypothesis footnote 1, p. 1, says is needed). Then

$$
T_g(x)=\frac{x}{\log x}\exp\Bigl(\frac{B\log\log x}{\log\log\log x}\bigl(1+o(1)\bigr)\Bigr)
$$

as $x\to\infty$, uniformly in $g$ with $1<|g|\le\log x$. The upper bound
implicit in this statement holds without the hypothesis.

## Proof pointer and use

**Read status: claims checked; proof not verified.** The statement was
checked on the page image of arXiv v1, p. 2, with footnote 1 on p. 1. The
paper obtains the unconditional upper bound (p. 2) from
$\ell_g(n)\le\lambda(n)$, with $\lambda$ Carmichael's function, and the
average order of $\lambda(n)$ found by Erdős, Pomerance and Schmutz, which
has the same form (display (2)). The lower bound's proof was not read.

[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|L568's periodic-conductor order import]]
records it as an average over moduli: it bounds no order at a prescribed
modulus, and its hypothesis includes Kummer fields $K_n$ that are not
abelian over $\mathbb Q$, which the Riemann hypothesis for Dirichlet
$L$-functions does not supply (the corpus's reading, not independently
reviewed).
