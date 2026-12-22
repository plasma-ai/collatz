---
name: evertse_ferretti_2013_quantitative_subspace/equation_1_1
title: "The finite-place Subspace Theorem (1.1)"
desc: "A finite union of proper subspaces over the chosen number field for a fixed system of local forms."
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
created: 2026-12-15T16:43:44Z
updated: 2026-12-15T16:43:44Z
---

# The finite-place Subspace Theorem (1.1)

[[evertse_ferretti_2013_quantitative_subspace/_index|Source and edition]]

***

## Statement

Fix a number field $K$, an integer $n\ge2$ and a finite set $S$
of places of $K$. At each $v\in S$ choose $n$ independent linear
forms $L_{v,j}$ in $n$ variables with coefficients in $K$.
The choices may differ from place to place.

At $v$ over $p$, including infinity, use the extension of the usual
absolute value at $p$ raised to $[K_v:\mathbb Q_p]/[K:\mathbb Q]$.
Write $\|x\|_v$ for the largest such absolute value of a coordinate
and $H(x)=\prod_v\|x\|_v$ for the product over all places.

Fix $\epsilon>0$. Finitely many proper $K$-linear subspaces of
$K^n$ together contain every nonzero $x\in K^n$ satisfying

$$
  \prod_{v\in S}\frac{\prod_{j=1}^n\|L_{v,j}(x)\|_v}{\|x\|_v^n}
       \le H(x)^{-n-\epsilon}.
$$

## Coverage and dependencies

**Read status: claims checked at statement level.** The field,
normalizations, hypotheses and conclusion were checked against
the journal page images, pp. 513–514 (file pages 1–2). The authors
recall the theorem in Section 1.1 and attribute the general choice
of places to Schlickewei. The proof in the cited work was not verified.
This statement gives no count of the subspaces.
