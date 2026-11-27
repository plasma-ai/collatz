---
name: kurlberg_2003_order_unimodular_matrices_modulo_integers/theorem_5
title: "Theorem 5: Serre's effective Chebotarev theorem under the Riemann hypothesis for the field"
desc: |
  Kurlberg's statement of Serre's effective Chebotarev theorem: for a finite
  Galois extension E/Q and a union C of conjugacy classes of its group G,
  if every nontrivial zero of zeta_E lies on Re s = 1/2, the primes p <= x
  with Frobenius in C number (|C|/|G|) pi(x) plus
  O((|C|/|G|) x^(1/2) (log D_E + [E:Q] log x)). Claims checked.
tags: []
sources: []
created: 2026-11-25T06:50:42Z
updated: 2026-11-25T06:50:42Z
---

# Theorem 5: Serre's effective Chebotarev theorem under the Riemann hypothesis for the field

[[kurlberg_2003_order_unimodular_matrices_modulo_integers/_index|Source digest]]

***

## Statement

**Theorem 5** (§ 2.3, pp. 4–5). Let $E/\mathbb Q$ be a finite Galois
extension with group $G$, degree $[E:\mathbb Q]$ and discriminant $D_E$. For
a prime $p$ let $\sigma_p$ be its Frobenius conjugacy class in $G$, and let
$C\subset G$ be a union of conjugacy classes. If every nontrivial zero of
$\zeta_E(s)$ lies on $\operatorname{Re}s=1/2$, then for $x\ge2$

$$
\#\{p\le x:\sigma_p\in C\}=\frac{|C|}{|G|}\pi(x)
+O\Bigl(\frac{|C|}{|G|}x^{1/2}\bigl(\log D_E+[E:\mathbb Q]\log x\bigr)\Bigr).
$$

The hypothesis concerns the zeta function of $E$ alone. The paper
attributes the theorem to Serre (its reference [10]) and introduces it as
a consequence of GRH (p. 4).

## Proof pointer and use

**Read status: claims checked; no proof in this source.** The statement was
checked clause by clause on the page images of arXiv v1, pp. 4–5. The
paper gives no proof; Serre's paper was not read for this card.

[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|L568's periodic-conductor order import]]
takes from it that a count of the Kummer classes it studies with a
square-root error term assumes the Riemann hypothesis for the Dedekind zeta
function of the field that cuts the classes out; for the non-abelian
fields there, the Riemann hypothesis for Dirichlet $L$-functions does not
supply it.
