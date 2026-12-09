---
name: evertse_ferretti_2013_quantitative_subspace/theorem_3_3
title: "Theorem 3.3: absolute height intervals"
desc: "Explicit interval count and width outside a computable exceptional space, without explicit interval locations."
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590.
created: 2026-10-27T17:25:42Z
updated: 2026-12-09T06:13:11Z
---

# Theorem 3.3: absolute height intervals

[[evertse_ferretti_2013_quantitative_subspace/_index|Source and edition]]

***

## Statement

Assume the complete fixed absolute-inequality data (3.1)–(3.6) on
[[evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Theorem 3.1's page]],
and use exactly its system (3.7), ordinary sup height $H$, coefficient
bounds $H^*,D$, form-count bound $R$, dimension $n\ge2$ and
$0<\varepsilon\le1$. Put

$$
\begin{aligned}
C_1&=\max\{(H^*)^{1/(3RD)},n^{n/\varepsilon}\},\\
m_1&=\left\lfloor10^8\,2^{2n}n^{14}\varepsilon^{-2}
                         \log(3\varepsilon^{-1}RD)\right\rfloor,\\
\omega_1&=3n\varepsilon^{-1}\log(3RD).
\end{aligned}
$$

There is a proper algebraic linear subspace $T\subset
\overline{\mathbb Q}^{n}$, defined over $K$ and effectively computable,
belonging to a finite collection depending only on the local forms.
There are also real numbers
$C_1\le H_1<\cdots<H_{m_1}$ such that every nonzero algebraic solution
$x$ of (3.7) satisfies

$$
x\in T\quad\hbox{or}\quad
H(x)\in[1,C_1)\ \cup\ \bigcup_{j=1}^{m_1}[H_j,H_j^{\omega_1}).
$$

The intervals have open upper endpoints. The source asserts existence
of the $H_j$, not a numerical or effective bound for their locations.
Their finite union implies a finite upper height bound outside $T$ for
fixed data, but the displayed constants do not compute that bound.
Finiteness of projective solutions then follows if the point field has
bounded degree, in particular for $K$-rational points; a height bound
alone is not finiteness over all $\overline{\mathbb Q}$.
No bound for points in $T$ and no one-orbit exclusion of $T$ is supplied.

## Coverage and dependency

**Read status: claims checked; proof not verified.** Theorem 3.3 on journal
pp 524–525 (files 12–13) and the complete hypotheses on p 523 (file 11) were
checked against images. The deduction on pp 533–534 (files 21–22) was read
for its height substitution and descent of the exceptional space; it
uses Theorem 2.3 and Lemmas 5.1–5.2. Those full dependencies and the main
interval theorem's proof were not verified. In particular, the height bound
for the distinguished twisted-height space is not automatically a bound
for every covering space in an application of Theorem 3.1.
