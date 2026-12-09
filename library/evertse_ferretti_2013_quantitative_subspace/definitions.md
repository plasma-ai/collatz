---
name: evertse_ferretti_2013_quantitative_subspace/definitions
title: "Definitions for twisted heights and coefficient costs"
desc: "The journal normalizations, extension conventions, determinant invariants and distinct sup and Euclidean heights."
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590.
created: 2026-10-27T17:25:42Z
updated: 2026-12-09T06:13:11Z
---

# Definitions for twisted heights and coefficient costs

[[evertse_ferretti_2013_quantitative_subspace/_index|Source and edition]]

***

## Absolute values and ordinary heights

All conventions here refer to the journal edition. Fields lie in a fixed
$\overline{\mathbb Q}$. For a number field $K$ and a place $v$ above
$p\in M_{\mathbb Q}$, put $a_K(v)=[K_v:\mathbb Q_p]/[K:\mathbb Q]$.
The normalized absolute value $\|\cdot\|_v$ restricts to
$|\cdot|_p^{a_K(v)}$ on $\mathbb Q$, where $|p|_p=p^{-1}$ and
$|\cdot|_\infty$ is the ordinary modulus. Thus the product formula holds.
For a finite extension $E/K$ and $w\mid v$ put

$$
e(w\mid v)=\frac{[E_w:K_v]}{[E:K]},\qquad
\|z\|_w=\|z\|_v^{e(w\mid v)}\ (z\in K),\qquad
\sum_{w\mid v}e(w\mid v)=1.
$$

The source denotes this relative degree by $d(w\mid v)$.
For a nonzero vector $x\in\overline{\mathbb Q}^{N}$ choose a number
field $E$ containing its coordinates and define

$$
H(x)=\prod_{w\in M_E}\max_j\|x_j\|_w.
$$

This is the absolute projective **sup-norm** height, independent of $E$ and
unchanged by nonzero algebraic scaling. For a primitive nonzero integer
vector, $H(x)=\max_j|x_j|$; for a general integer vector divide by its
coordinate gcd first. For a form $L=\sum_j\alpha_jX_j$, distinguish

$$
H(L)=H((\alpha_j)_j),\qquad
H^*(L)=H(1,\alpha_1,\ldots,\alpha_n),\qquad
K(L)=K(\alpha_1,\ldots,\alpha_n).
$$

$H^*$ and $K(L)$ use the actual coefficients, not their projective ratios.
Rescaling a form can change both. A consumer must pay for its chosen
coefficients even when the zero locus is unchanged.

All logarithms in the displayed theorem bounds are natural. Square brackets
around the positive expressions defining interval counts are represented
by the floor notation $\lfloor\cdot\rfloor$.

## Common twisted-height hypotheses: (2.4)–(2.10)

Fix a number field $K$, an integer $n\ge2$, and, for every $v\in M_K$,
a linearly independent tuple $L_1^{(v)},\ldots,L_n^{(v)}$ of linear forms
in $K[X_1,\ldots,X_n]$. The set of distinct forms over all places is finite:

$$
\bigcup_{v\in M_K}\{L_1^{(v)},\ldots,L_n^{(v)}\}
 =\{L_1,\ldots,L_r\}.
$$

Fix reals $c_{iv}$ and real parameters $\delta,R$ with

$$
\begin{gathered}
c_{1v}=\cdots=c_{nv}=0\quad\hbox{outside finitely many places},\\
\sum_{i=1}^n c_{iv}=0\quad\hbox{for every }v,\qquad
\sum_{v\in M_K}\max_i c_{iv}\le1,\\
0<\delta\le1,\qquad R\ge r.
\end{gathered}
$$

In particular $R\ge n$. Here $R$ bounds a number of forms; it is neither
vector-space rank nor multiplicative-group rank. Local independence gives
rank $n$ at every place. The local zero-sum assumption is stronger than
merely writing a global zero sum; translations from other conventions
must be justified.

Define the two distinct determinant quantities

$$
\Delta_{\mathcal L}=
 \prod_{v\in M_K}\|\det(L_1^{(v)},\ldots,L_n^{(v)})\|_v,
\qquad
H_{\mathcal L}=
 \prod_{v\in M_K}\max_{1\le i_1<\cdots<i_n\le r}
 \|\det(L_{i_1},\ldots,L_{i_n})\|_v.
$$

Determinants use coefficient rows. Both products are finite in the usual
sense that all but finitely many factors equal one. The second is the
projective height of the vector of all maximal minors, hence at least one;
the first need not be one, since the selected determinant can vary with
place. Neither is the maximum of the individual coefficient heights.

For $Q\ge1$ and $x\in K^n$, the twisted height is

$$
H_{\mathcal L,c,Q}(x)=\prod_{v\in M_K}
 \max_i\bigl(\|L_i^{(v)}(x)\|_v Q^{-c_{iv}}\bigr).
$$

Set it to zero at $x=0$. For algebraic $x$ choose $E/K$ containing its
coordinates and extend data to $w\mid v$ by
$L_i^{(w)}=L_i^{(v)}$ and $c_{iw}=e(w\mid v)c_{iv}$; take the same product
over $M_E$. This defines a height independent of $E$ and invariant under
nonzero algebraic scaling. There is **no** determinant divisor in this
height. The small-point condition uses $\Delta_{\mathcal L}^{1/n}$
on its right-hand side.

## Euclidean heights for the distinguished subspace

For an infinite place $w$ of $E$ choose an embedding
$\sigma_w:E\hookrightarrow\mathbb C$, and set
$s(w)=[E_w:\mathbb R]/[E:\mathbb Q]$. Define

$$
\|x\|_{w,2}=\left(\sum_j|\sigma_w(x_j)|^2\right)^{s(w)/2}
\quad(w\mid\infty),\qquad
\|x\|_{w,2}=\max_j\|x_j\|_w\quad(w\nmid\infty),
\qquad H_2(x)=\prod_w\|x\|_{w,2}.
$$

For a linear form use its coefficient vector. For a subspace $T$ of
dimension $k$, $0<k<n$, and any basis $x_1,\ldots,x_k$, put
$H_2(T)=H_2(x_1\wedge\cdots\wedge x_k)$, where the exterior coordinates
are all $k$-by-$k$ minors. Set $H_2(\{0\})=H_2(\overline{\mathbb Q}^{n})=1$.
The value is independent of basis and field. For vectors of length $n$,
$H(x)\le H_2(x)\le\sqrt n H(x)$; the subspace coordinates have their own
length $\binom nk$.

## Coverage

**Read status: claims checked for these definitions; no source proof verified.**
Images checked: printed p 513 (file 1), pp 518–520 (files 6–8), p 523 (file 11),
pp 534–536 (files 22–24), including (2.1)–(2.15), the Section 3 coefficient
conventions and Sections 6.1–6.3. Only the stated definitions and elementary
normalization consequences are extracted. The definitions do not supply
small-product, coefficient-growth or exceptional-space avoidance estimates
for an integer orbit.
