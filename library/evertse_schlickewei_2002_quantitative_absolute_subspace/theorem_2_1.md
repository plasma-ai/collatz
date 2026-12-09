---
name: evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_2_1
title: "Theorem 2.1: absolute parametric subspace count"
desc: "Exact preprint count and strict Q threshold, with fixed data and one exceptional space for each Q."
tags: []
sources:
- Evertse and Schlickewei, A quantitative version of the Absolute Subspace Theorem, 105-page author preprint linked with the 2002 publication.
created: 2026-10-27T17:25:42Z
updated: 2026-12-09T06:13:11Z
---

# Theorem 2.1: absolute parametric subspace count

[[evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Source and edition]]

***

## Statement in the selected preprint

Use the complete Section 2 data and normalized twisted height in
[[evertse_schlickewei_2002_quantitative_absolute_subspace/definitions|the definitions]]:
$n\ge2$, number field $K$, a rank-$n$ family of $r$ forms, an independent
local tuple at every place, finite-support real weights, global total
weight zero and sum of local maximal weights at most $1$.
Fix $0<\delta\le1$.

There is a finite list of proper $\overline{\mathbb Q}$-linear subspaces
$T_1,\ldots,T_t\subset\overline{\mathbb Q}^{n}$, each defined over $K$,
with

$$
t\le 4^{(n+8)^2}\delta^{-n-4}\log(2r)\log\log(2r),
$$

such that for every real parameter

$$
Q>\max\{\mathcal H^{1/\binom rn},\ n^{2/\delta}\}
$$

one member of that list contains **all** the points satisfying
$H_{Q,c}(x)\le Q^{-\delta}$.
In quantifiers, the list is fixed before $Q$ is chosen, while its index
$i=i(Q)$ may depend on $Q$ and may not depend on $x$ at that fixed $Q$.
The strict $>$ at the threshold and the weak $\le$ in the height inequality
are part of the selected text, (2.17)–(2.18).

No degree of $K$, number of places in the weight support, or separate
coefficient-height bound occurs in the count. Coefficients still enter
through $\mathcal H$, the twisted height and the spaces. The result bounds
a list of spaces; it supplies neither their heights nor the last parameter
at which a solution can occur. Forms and weights remain fixed throughout
this assertion.

## Edition and reading limits

**Read status: claims checked in the author preprint; proof not verified.**
Theorem 2.1 is on printed/file pp 7–8, (2.14)–(2.18). Its definitions are
checked on pp 2,5–7 as recorded on the definitions page. The extraction was
compared clause by clause with those page images. The proof occupies
Sections 5–19, with field-of-definition work in Section 4; it has not been
re-derived here. Thus extraction alone does not turn an unrefereed version
into a verified premise.

The later journal paper's restatement on printed p 520 has threshold
$Q\ge\max\{H_{\mathcal L}^{1/R},n^{2/\delta}\}$, in its own conventions.
That is a separate textual subject. The 2002 journal edition prints
Theorem 2.1 on printed p 27 with the same displays (2.14)–(2.18) as the
preprint, the strict threshold $Q>\max\{\mathcal H^{1/\binom rn},n^{2/\delta}\}$
among them, compared on the page images; the journal's definitions that the
statement cites were not compared. Do not silently replace $\binom rn$ by $r$ or $R$, or $>$ by $\ge$.
The stronger result in the later paper has its own canonical
[[evertse_ferretti_2013_quantitative_subspace/theorem_2_1|Theorem 2.1 page]].
