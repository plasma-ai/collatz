---
name: kurlberg_2003_order_unimodular_matrices_modulo_integers
title: "Kurlberg (2003): On the order of unimodular matrices modulo integers"
desc: |
  On GRH, taken as the Riemann hypothesis for the Dedekind zeta function of
  every number field, the order of an integer b != 0, +-1 modulo N is
  >> N^(1-eps) for a density-one set of N; the paper states Serre's
  effective Chebotarev theorem under the Riemann hypothesis for the field
  itself. Claims checked on arXiv v1; proofs not verified.
tags: []
sources: []
license: reserved
created: 2026-11-25T06:50:42Z
updated: 2026-11-25T15:16:33Z
---

# Kurlberg (2003): On the order of unimodular matrices modulo integers

[[_index|..]]

[[kurlberg_2003_order_unimodular_matrices_modulo_integers/theorem_1|theorem_1]]: For an integer b != 0, +-1 and on GRH (the Riemann hypothesis for the
Dedekind zeta function of every number field), the integers N with
ord_N(b) >> N^(1-eps) have density one. Claims checked; proof not
verified.

[[kurlberg_2003_order_unimodular_matrices_modulo_integers/theorem_5|theorem_5]]: Kurlberg's statement of Serre's effective Chebotarev theorem: for a finite
Galois extension E/Q and a union C of conjugacy classes of its group G,
if every nontrivial zero of zeta_E lies on Re s = 1/2, the primes p <= x
with Frobenius in C number (|C|/|G|) pi(x) plus
O((|C|/|G|) x^(1/2) (log D_E + [E:Q] log x)). Claims checked.

***

## Source and access

Pär Kurlberg, *On the order of unimodular matrices modulo integers*,
**Acta Arithmetica** 110 (2003), no. 2, 141–151,
[doi:10.4064/aa110-2-4](https://doi.org/10.4064/aa110-2-4). The edition read
here is the preprint
[arXiv:math/0202053v1](https://arxiv.org/abs/math/0202053v1), submitted
February 6, 2002, the only arXiv version, available as a
[PDF](https://arxiv.org/pdf/math/0202053v1); it is headed "preliminary
version". All page and result locators below refer to that preprint; the
journal print was not compared. The page images supply the statements.

The arXiv abstract page links arXiv's
[assumed license for 1991–2003 submissions](https://arxiv.org/licenses/assumed-1991-2003/),
observed on 2026-11-25 UTC. Its term is `reserved`. No file of this source is
held: no license on record permits its redistribution.

## Setup and results

For an integer $b$ and a modulus $N$ prime to $b$, $\operatorname{ord}_N(b)$
is the multiplicative order of $b$ modulo $N$. § 2.1 (p. 3) fixes the
paper's hypothesis: GRH means that, for every number field $F$, every
nontrivial zero of the Dedekind zeta function $\zeta_F$ lies on
$\operatorname{Re}s=1/2$. A reference Lean form of this GRH is
[[mccorvie_2026_lean_formalization_masullo_music_primes/dedekind_zeta_zeros_on_line|the definition DedekindZetaZerosOnLine of a community Lean formalization of Masullo's manuscript]],
a statement and not a proved result, which speaks of the zeros of $\zeta_F$
with $0<\operatorname{Re}s<1$ for every number field $F$; that these are the
nontrivial zeros, so that the two statements agree, is the corpus's reading,
not independently reviewed.

The introduction (§ 1, p. 1) reports two results of Erdős and Murty for
$b\ne0,\pm1$: without any hypothesis, some $\delta>0$ has
$\operatorname{ord}_p(b)\ge p^{1/2}\exp((\log p)^\delta)$ for a density-one
set of primes $p$; and, under GRH, $\operatorname{ord}_p(b)>p/f(p)$ for a
density-one set of primes, for any increasing $f$ tending to infinity. These
are Kurlberg's reports; Erdős and Murty's paper was not read.

The corpus consumes two results of the paper.
[[kurlberg_2003_order_unimodular_matrices_modulo_integers/theorem_1|Theorem 1]]
(p. 2) gives, on GRH, $\operatorname{ord}_N(b)\gg N^{1-\varepsilon}$ for a
density-one set of integers $N$.
[[kurlberg_2003_order_unimodular_matrices_modulo_integers/theorem_5|Theorem 5]]
(pp. 4–5) is Serre's effective Chebotarev density theorem for a finite
Galois extension $E/\mathbb Q$, stated under the Riemann hypothesis for
$\zeta_E$ alone. Theorems 2 and 3, on the order of a hyperbolic matrix in
$SL_2(\mathbb Z)$, are the paper's main subject and are not consumed.

## Reading status and use

**Read status: claims checked; proofs not verified.** The definition of
§ 2.1, the Erdős–Murty reports of § 1, Theorem 1 and Theorem 5 were checked
clause by clause against the page images of arXiv v1. The proof of
Theorems 1 and 3 (§ 4, pp. 9–11) was read for structure; it gives details
only for Theorem 3. Serre's paper, the source of Theorem 5, was not read
for this card.

[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|L568's periodic-conductor order import]]
names Theorem 1 and the Erdős–Murty reports among the published order
bounds it audits, takes the reach of their hypothesis from § 2.1, and takes
from Theorem 5 that the effective Chebotarev count assumes the Riemann
hypothesis for the field that cuts out the counted classes.
