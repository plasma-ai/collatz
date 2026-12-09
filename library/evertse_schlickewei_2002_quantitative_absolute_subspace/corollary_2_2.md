---
name: evertse_schlickewei_2002_quantitative_absolute_subspace/corollary_2_2
title: "Corollary 2.2: descent to a prescribed subfield"
desc: "The same parametric count over a subfield requires a maximum over all its Galois conjugates."
tags: []
sources:
- Evertse and Schlickewei, A quantitative version of the Absolute Subspace Theorem, 105-page author preprint linked with the 2002 publication.
created: 2026-10-27T17:25:42Z
updated: 2026-12-09T06:13:11Z
---

# Corollary 2.2: descent to a prescribed subfield

[[evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Source and edition]]

***

## Statement

Assume all hypotheses of
[[evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_2_1|Theorem 2.1]],
with the same fixed family, weights, $\delta$, $\mathcal H$ and normalized
height $H_{Q,c}$. In addition let $E\subseteq K$ be a number field.
For $\sigma\in\operatorname{Gal}(\overline{\mathbb Q}/E)$, write
$\sigma(x)=(\sigma(x_1),\ldots,\sigma(x_n))$.

There is a fixed list of proper subspaces $T'_1,\ldots,T'_t$ of
$\overline{\mathbb Q}^{n}$, all defined over $E$, such that

$$
t\le4^{(n+8)^2}\delta^{-n-4}\log(2r)\log\log(2r),
$$

and, for every

$$
Q>\max\{\mathcal H^{1/\binom rn},n^{2/\delta}\},
$$

there is an index $i=i(Q)$ for which

$$
\left\{x\in\overline{\mathbb Q}^{n}:
\max_{\sigma\in\operatorname{Gal}(\overline{\mathbb Q}/E)}
H_{Q,c}(\sigma(x))\le Q^{-\delta}\right\}\subseteq T'_i.
$$

The coefficient field is still $K$. The output spaces descend to $E$
because the hypothesis controls every $E$-conjugate; a bound on only the
identity conjugate does not give this conclusion. For $x\in E^n$ the
conjugates coincide, but the theorem itself permits algebraic points.

## Coverage and proof location

**Read status: claims checked in the author preprint; proof not verified.**
Printed/file p 8, (2.19)–(2.21), and the full hypotheses imported from
Theorem 2.1 were compared with page images. The proof location is Section 4
and its dependence on Theorem 2.1, as the organization on p 11 states.
Neither that proof nor the 2002 journal version was checked. The threshold
version limitation on the theorem page applies unchanged.
