---
name: evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_3_1
title: "Theorem 3.1: absolute product inequality"
desc: "The preprint product-inequality count retains place count, coefficient degree and the Euclidean-height threshold."
tags: []
sources:
- Evertse and Schlickewei, A quantitative version of the Absolute Subspace Theorem, 105-page author preprint linked with the 2002 publication.
created: 2026-10-27T17:25:42Z
updated: 2026-12-09T06:13:11Z
---

# Theorem 3.1: absolute product inequality

[[evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Source and edition]]

***

## Data and conclusion

Fix $n\ge2$, a number field $E$, and a finite set $S\subset M_E$ of size
$s$. For each $v\in S$ fix an independent tuple of algebraic linear forms
$L_1^{(v)},\ldots,L_n^{(v)}$ in $n$ variables. Use the absolute values,
fixed extensions, local norms $N_{E,v}$, Euclidean absolute height $H_2$
and projective coefficient field $E(L)$ defined in
[[evertse_schlickewei_2002_quantitative_absolute_subspace/definitions|Section 3 conventions]].
Assume a degree bound $D\ge1$ and a real coefficient-height bound $H$ with

$$
[E(L_i^{(v)}):E]\le D,\qquad H_2(L_i^{(v)})\le H
\quad(v\in S,\ 1\le i\le n),\qquad 0<\delta<1.
$$

Unlike Section 20, no coefficient is required to equal $1$.
Write $\Delta=\prod_{v\in S}\|\det(L_1^{(v)},\ldots,L_n^{(v)})\|_v$.
All nonzero algebraic vectors $x\in\overline{\mathbb Q}^{n}$ with

$$
\prod_{v\in S}\prod_{i=1}^n
 \max_{\sigma\in\operatorname{Gal}(\overline{\mathbb Q}/E)}
 \frac{\|L_i^{(v)}(\sigma(x))\|_v}{N_{E,v}(\sigma(x))}
 \le \Delta H_2(x)^{-n-\delta},
\qquad H_2(x)>\max\{n^{4n/\delta},H\},
$$

are contained in a union of at most

$$
(3n)^{2ns}\,2^{3(n+9)^2}\,
\delta^{-ns-n-4}\log(4D)\log\log(4D)
$$

proper subspaces of $\overline{\mathbb Q}^{n}$ defined over $E$.
The maxima are taken separately for each pair $(i,v)$, before multiplying.
Zero may be added to the union, but is excluded from the ratios.

This count does not require a single field of degree $D$ containing every
coefficient: $D$ bounds each projective coefficient field separately.
The compositum can have degree as large as $D^{ns}$. The stated count
retains $s$ and makes no claim that it stays bounded as the number of
places or the dimension grows. It also gives no upper height bound for
all solutions or for the covering spaces.

## Coverage and dependencies

**Read status: claims checked in the author preprint; proof not verified.**
Printed/file p 11, (3.10)–(3.12), and hypotheses (3.6)–(3.9) on p 10,
height (3.1)–(3.2) on p 9 and absolute values p 2 were checked on page
images. The strict range $\delta<1$ and strict height cutoff are retained.
Sections 20–21 deduce the result from Corollary 2.2, using the
[[evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_20_1|simultaneous-inequality theorem]];
those full proofs and the journal edition have not been checked.
