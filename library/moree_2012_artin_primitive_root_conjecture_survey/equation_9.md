---
name: moree_2012_artin_primitive_root_conjecture_survey/equation_9
title: "Equation (9): Hooley's theorem under Hooley's Riemann Hypothesis"
desc: |
  As Moree states Hooley's 1967 theorem: for g not -1 and not a square, if
  the Riemann hypothesis holds for the fields Q(zeta_k, g^(1/k)) with k
  squarefree, the primes up to x with primitive root g number x/log x times
  the sum of mu(k)/[Q(zeta_k, g^(1/k)):Q], up to O_g(x log log x/log^2 x).
  The survey names the assumption HRH. Claims checked; Hooley not read.
tags: []
sources: []
created: 2026-11-25T06:50:42Z
updated: 2026-11-25T15:16:33Z
---

# Equation (9): Hooley's theorem under Hooley's Riemann Hypothesis

[[moree_2012_artin_primitive_root_conjecture_survey/_index|Source digest]]

***

## Statement

For an integer $g$, $\mathcal P(g)(x)$ counts the primes $p\le x$ for which
$g$ is a primitive root modulo $p$, and $\zeta_k$ is a primitive $k$-th root
of unity. The survey states (§ 5, p. 10), for $g\ne-1$ and $g$ not a
square, that Hooley proved in 1967: if the Riemann hypothesis holds for the
number fields $\mathbb Q(\zeta_k,g^{1/k})$ with $k$ squarefree, then

$$
\mathcal P(g)(x)=\frac{x}{\log x}\sum_{k=1}^\infty
\frac{\mu(k)}{[\mathbb Q(\zeta_k,g^{1/k}):\mathbb Q]}
+O_g\Bigl(\frac{x\log\log x}{\log^2x}\Bigr).
\tag{9}
$$

Display (10) evaluates the sum explicitly. The survey names the assumption
on the fields $\mathbb Q(\zeta_k,g^{1/k})$, $k$ squarefree, Hooley's
Riemann Hypothesis (HRH) (p. 10). The survey prints the condition on $g$ as
"$g\ne-1$ or a square", which the text just above it (p. 10) states as
$g\ne-1$ and $g$ not a square.

## Proof pointer and use

**Read status: claims checked; no proof checked.** The statement and the
definition of HRH were checked on the page image of v2, p. 10. § 6
(pp. 10–12) sketches Hooley's proof for $g=2$ and was read only at its
opening, where the hypothesis enters through a count of the primes that
split completely in $\mathbb Q(\zeta_l,2^{1/l})$ (display (11)), a case of
[[moree_2012_artin_primitive_root_conjecture_survey/equation_5|equation (5)]].
Hooley's paper was not read for this card.

[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/dlog_avoidance_count/_index|L568's dlog-avoidance lead]]
takes from it the statement of HRH for $g=2$. For $k=1$ and $k=2$ the
fields are $\mathbb Q$ and $\mathbb Q(\sqrt2)$, abelian over $\mathbb Q$,
where the Riemann hypothesis for Dirichlet $L$-functions supplies the
hypothesis; for every $k$ with an odd prime factor $l$ the field contains
$\mathbb Q(\zeta_l,2^{1/l})$, which is not abelian over $\mathbb Q$, and
there the hypothesis is not supplied (the corpus's reading, not
independently reviewed). A reference Lean form of HRH is
[[mccorvie_2026_lean_formalization_masullo_music_primes/dedekind_zeta_zeros_on_line|the definition DedekindZetaZerosOnLine of a community Lean formalization of Masullo's manuscript]],
a statement and not a proved result: HRH is its restriction to the fields
$\mathbb Q(\zeta_k,g^{1/k})$ with $k$ squarefree (the corpus's reading, not
independently reviewed).
