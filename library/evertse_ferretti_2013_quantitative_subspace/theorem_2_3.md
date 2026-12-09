---
name: evertse_ferretti_2013_quantitative_subspace/theorem_2_3
title: "Theorem 2.3: height intervals outside a distinguished space"
desc: "The explicit interval count and width leave interval locations unknown; the distinguished space has a separate coefficient-height bound."
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590.
created: 2026-10-27T17:25:42Z
updated: 2026-12-09T06:13:11Z
---

# Theorem 2.3: height intervals outside a distinguished space

[[evertse_ferretti_2013_quantitative_subspace/_index|Source and edition]]

***

## The distinguished space

Use all the
[[evertse_ferretti_2013_quantitative_subspace/definitions|common twisted-height data and height definitions]].
For a $k$-dimensional algebraic linear subspace $U$ put $w_v(0)=0$ and,
when $k>0$,

$$
w_v(U)=\min\{c_{i_1v}+\cdots+c_{i_kv}:
 L_{i_1}^{(v)}|_U,\ldots,L_{i_k}^{(v)}|_U
 \text{ are linearly independent}\},\qquad w(U)=\sum_{v\in M_K}w_v(U).
$$

The minimum runs through the $k$-element selections of the local tuple.
The sum is finite because the weights have finite support. Define
$T=T(\mathcal L,c)$ as the proper subspace maximizing
$w(U)/(n-\dim U)$, choosing minimal dimension among maximizers.
The source establishes existence, uniqueness and definition over $K$
(Lemma 15.2; statement recalled in (2.21)).

The accompanying assertion on p 522, using Proposition 17.5, is

$$
H_2(T)\le\left(\max_{v,i}H_2(L_i^{(v)})\right)^{4^n}.
$$

The exponent is $4^n$, not $4n$. The source states that $T$ is effectively
computable and belongs to a finite collection depending only on the forms.
This bound concerns this distinguished $T$, not every space in Theorem
2.1's covering list. Its $H_2$ is the Euclidean exterior-coordinate height
from the definitions page, not $H_{\mathcal L}$ or $H^*$.

## Interval assertion

Put

$$
\begin{aligned}
C_0&=\max\{H_{\mathcal L}^{1/R},n^{1/\delta}\},\\
m_0&=\left\lfloor10^5\,2^{2n}n^{10}\delta^{-2}
                       \log(3\delta^{-1}R)\right\rfloor,\\
\omega_0&=\delta^{-1}\log(3R).
\end{aligned}
$$

There are real numbers $C_0\le Q_1<\cdots<Q_{m_0}$ such that, whenever
$Q\ge1$ and

$$
\{x\in\overline{\mathbb Q}^{n}:
H_{\mathcal L,c,Q}(x)\le\Delta_{\mathcal L}^{1/n}Q^{-\delta}\}
\not\subseteq T,
$$

one has

$$
Q\in[1,C_0)\ \cup\ \bigcup_{j=1}^{m_0}[Q_j,Q_j^{\omega_0}).
$$

Every upper endpoint is excluded. The assertion bounds the number and
multiplicative widths of the intervals, not their locations $Q_j$.
It gives no computable last $Q$ merely by displaying $m_0,\omega_0$ or
$H_2(T)$. Points in $T$ are not bounded by this interval assertion, and
no orbit-specific exclusion of $T$ is included.

## Coverage and proof location

**Read status: claims checked; proof not verified.** Printed pp 521–522
(files 9–10), definitions (2.19)–(2.21) and statement (2.22)–(2.25),
were checked on images with the complete common hypotheses. The auxiliary
height definition was checked on pp 534–536 (files 22–24) and the displayed
$4^n$ bound cross-checked at Proposition 17.5, p 579 (file 67).
Only its advertised consequence for $T$ is extracted; the full filtration
proposition is not extracted or verified. Lemma 15.2 and the proof of
Theorem 2.3 in Sections 8–18 are dependencies, not verified proofs here.
