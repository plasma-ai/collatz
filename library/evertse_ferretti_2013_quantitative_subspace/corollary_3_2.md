---
name: evertse_ferretti_2013_quantitative_subspace/corollary_3_2
title: "Corollary 3.2: product inequality and unresolved cutoff"
desc: "The printed product count is available, but the H0 threshold is not a fully resolved numerical premise."
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590.
created: 2026-10-27T17:25:42Z
updated: 2026-12-09T06:13:11Z
---

# Corollary 3.2: product inequality and unresolved cutoff

[[evertse_ferretti_2013_quantitative_subspace/_index|Source and edition]]

***

## Printed data and conclusion

Retain the notation and assumptions (3.1)–(3.6) of
[[evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Theorem 3.1]],
including its ordinary sup height, actual coefficient field, $H^*$ and $D$,
$0<\varepsilon\le1$, and independent local forms. The exponents $d_{iv}$
are not used in the product inequality. Set

$$
s=|S|,\qquad
\Delta=\prod_{v\in S}\|\det(L_1^{(v)},\ldots,L_n^{(v)})\|_v.
$$

The source considers nonzero algebraic vectors satisfying

$$
\prod_{v\in S}\prod_{i=1}^n
\max_{\sigma\in G_K}
\frac{\|L_i^{(v)}(\sigma(x))\|_v}{\|\sigma(x)\|_v}
\le\Delta H(x)^{-n-\varepsilon}.
$$

It states that the solutions with $H(x)\ge H_0$ lie in a union of at most

$$
(9n^2\varepsilon^{-1})^{ns}\,
10^{10}\,2^{2n}n^{15}\varepsilon^{-3}
\log(3\varepsilon^{-1}D)
\log\bigl(\varepsilon^{-1}\log(3D)\bigr)
$$

proper subspaces of $\overline{\mathbb Q}^{n}$ defined over $K$.
Each maximum precedes the product. The displayed count involves $s$ and
$D$ but not $R$; this does not license dropping other coefficient or height
conditions. Zero is omitted from the ratios and may be added to the union.

## Cutoff limitation

**The numerical cutoff is unresolved in this extraction.** On journal
p 524 the corollary uses $H_0$ without defining it there; the preceding
Theorem 3.1 defines $C_1$. On p 533 the proof of Theorem 3.1 writes

$$
\bigl(\max\{(H^*)^{1/(3RD)},n^{n/\varepsilon}\}\bigr)^{1+\varepsilon/n}
 =H_0^{1+\varepsilon/n}.
$$

Thus that proof uses $H_0=C_1$ for its simultaneous system. This provides
a plausible notation identification, but does not by itself check the
product-to-simultaneous reduction or its saving and height losses.
The source gives Corollary 3.2 without a proof, directing the reader to
Section 21 of the earlier paper with Theorem 3.1 substituted for its
Theorem 20.1. That reduction has not been reconstructed here for the
journal constants. The count is recorded exactly as printed; a consumer
must not use a silently assigned numerical $H_0$ from this page.

The
[[evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_3_1|2002 preprint's product theorem]]
has its own explicit, different Euclidean-height threshold and may be
consulted with its version and premise limitations. It does not resolve
the later corollary by substitution.

## Coverage

**Read status: partial statement coverage; not a complete claims-checked
numerical result.** The journal's product setup, count and printed $H_0$
condition, p 524 (file 12), were compared with its image, together with
(3.1)–(3.6) p 523 and the $H_0$ occurrence in the proof on p 533 (file 21).
The full proof of the cited product reduction remains unread for this
purpose. No correction to the held text or independently verified repair
is asserted.
