---
name: kurlberg_pomerance_2013_problem_arnold_average_multiplicative_order
title: "Kurlberg–Pomerance (2013): On a problem of Arnold: the average multiplicative order of a given integer"
desc: |
  Under the Riemann hypothesis for the Dedekind zeta functions of the Kummer
  fields Q(e^(2 pi i/n), g^(1/n)), n > 1, the average order of g modulo
  n <= x, over n prime to g, is (x/log x) exp((B + o(1)) log log x /
  log log log x) with an explicit B, uniformly for 1 < |g| <= log x; the
  upper bound needs no hypothesis. Claims checked on arXiv v1.
tags: []
sources: []
license: reserved
created: 2026-11-25T06:50:42Z
updated: 2026-11-25T15:16:33Z
---

# Kurlberg–Pomerance (2013): On a problem of Arnold: the average multiplicative order of a given integer

[[_index|..]]

[[kurlberg_pomerance_2013_problem_arnold_average_multiplicative_order/theorem_1|theorem_1]]: Under the Riemann hypothesis for the Dedekind zeta functions of the Kummer
fields Q(e^(2 pi i/n), g^(1/n)), n > 1, T_g(x) = (x/log x) exp((B log log x
/ log log log x)(1 + o(1))) as x tends to infinity, uniformly for
1 < |g| <= log x, with B = 0.3453720641...; the upper bound holds
unconditionally. Claims checked; proof not verified.

***

## Source and access

Pär Kurlberg and Carl Pomerance, *On a problem of Arnold: the average
multiplicative order of a given integer*, **Algebra & Number Theory** 7
(2013), no. 4, 981–999,
[doi:10.2140/ant.2013.7.981](https://doi.org/10.2140/ant.2013.7.981). The
edition read here is the preprint
[arXiv:1108.5209v1](https://arxiv.org/abs/1108.5209v1), submitted August
25, 2011, the only arXiv version, available as a
[PDF](https://arxiv.org/pdf/1108.5209v1). All page and result locators
below refer to that preprint; the journal print was not compared. The page
images supply the statements.

The arXiv record links the
[non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/),
observed on 2026-11-25 UTC. Its term is `reserved`. No file of this source is
held: no license on record permits its redistribution.

## Setup and results

For coprime integers $g,n$ with $n>0$ and $|g|>1$, $\ell_g(n)$ is the
multiplicative order of $g$ modulo $n$, and
$T_g(x)=\frac1x\sum_{n\le x,\,(n,g)=1}\ell_g(n)$ is its average (p. 1).
Footnote 1 (p. 1) says that what its GRH results need is the Riemann
hypothesis for the Dedekind zeta function of the Kummer field
$K_n=\mathbb Q(e^{2\pi i/n},g^{1/n})$ for every $n>1$. A reference Lean
form of that hypothesis is
[[mccorvie_2026_lean_formalization_masullo_music_primes/dedekind_zeta_zeros_on_line|the definition DedekindZetaZerosOnLine of a community Lean formalization of Masullo's manuscript]],
a statement and not a proved result: the hypothesis is its restriction to the
fields $K_n$, $n>1$, of each $g$ that Theorem 1 concerns (the corpus's
reading, not independently reviewed).

The corpus consumes
[[kurlberg_pomerance_2013_problem_arnold_average_multiplicative_order/theorem_1|Theorem 1]]
(p. 2): under that hypothesis $T_g(x)$ has the average order of
Carmichael's function, uniformly for $1<|g|\le\log x$, and the upper bound
holds without it.

## Reading status and use

**Read status: claims checked; proofs not verified.** § 1 (pp. 1–3), with
the definition of $T_g$, footnote 1, the constant $B$ of display (1) and
Theorem 1, was checked against the page images of arXiv v1. The proofs were
not read.

[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|L568's periodic-conductor order import]]
names Theorem 1 among the published order bounds it audits, as an average
statement whose hypothesis includes Kummer fields that are not abelian over
$\mathbb Q$.
