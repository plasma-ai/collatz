---
name: evertse_ferretti_2013_quantitative_subspace/theorem_3_1
title: "Theorem 3.1: absolute simultaneous inequalities"
desc: "A quantitative union bound with explicit inhomogeneous coefficient, field-degree and height costs."
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590.
created: 2026-10-27T17:25:42Z
updated: 2026-12-09T06:13:11Z
---

# Theorem 3.1: absolute simultaneous inequalities

[[evertse_ferretti_2013_quantitative_subspace/_index|Source and edition]]

***

## Full absolute-inequality data

Let $K\subset\overline{\mathbb Q}$ be a number field, $n\ge2$ an integer,
and $S\subset M_K$ finite. At each $v\in S$ choose an extension of the
normalized absolute value of **$K$** to $\overline{\mathbb Q}$ and then
keep it fixed. For algebraic $x$ put $\|x\|_v=\max_j\|x_j\|_v$ using
that extension. Let $G_K=\operatorname{Gal}(\overline{\mathbb Q}/K)$
act coordinatewise on $x$. Use the absolute projective sup height $H(x)$,
inhomogeneous coefficient height $H^*(L)$ and coefficient field $K(L)$
from the
[[evertse_ferretti_2013_quantitative_subspace/definitions|definitions page]].

For every $v\in S$ choose algebraic linear forms
$L_1^{(v)},\ldots,L_n^{(v)}$ of rank $n$. Suppose

$$
\begin{gathered}
H^*(L_i^{(v)})\le H^*,\qquad [K(L_i^{(v)}):K]\le D,\\
\#\bigcup_{v\in S}\{L_1^{(v)},\ldots,L_n^{(v)}\}\le R,
\end{gathered}
$$

where $R$ is a real form-count bound. Here $D\ge1$ bounds each individual
coefficient-field degree, not necessarily their compositum; $H^*\ge1$.
Fix reals $d_{iv}\le0$ with

$$
\sum_{v\in S}\sum_{i=1}^n d_{iv}=-n-\varepsilon,
\qquad 0<\varepsilon\le1,
\qquad A_v=\|\det(L_1^{(v)},\ldots,L_n^{(v)})\|_v^{1/n}.
$$

These are (3.1)–(3.6). The $d_{iv}$ are exponents, not field degrees.
This setup differs from the twisted-height setup: coefficients need not
lie in $K$, and only the finite set $S$ is specified. The Galois maximum
below is therefore essential.

## Conclusion

Consider nonzero $x\in\overline{\mathbb Q}^{n}$ satisfying the fixed
system

$$
\max_{\sigma\in G_K}
 \frac{\|L_i^{(v)}(\sigma(x))\|_v}{\|\sigma(x)\|_v}
 \le A_v H(x)^{d_{iv}}
\quad(v\in S,\ 1\le i\le n).
$$

Those with

$$
H(x)\ge C_1:=\max\{(H^*)^{1/(3RD)},n^{n/\varepsilon}\}
$$

lie in a union of at most

$$
10^9\,2^{2n}n^{14}\varepsilon^{-3}
 \log(3\varepsilon^{-1}RD)
 \log\bigl(\varepsilon^{-1}\log(3RD)\bigr)
$$

proper $\overline{\mathbb Q}$-linear spaces, all defined over $K$.
This is a union conclusion for the solution set, not a single-space
conclusion at each ordinary height. The cutoff includes equality.
The source prints a domain including zero, but the displayed ratios are
only defined for nonzero vectors; adding zero to the covering union has
no mathematical effect.

The bound has no separate $|S|$ or $[K:\mathbb Q]$ term, but retaining a
bounded $R,D,H^*$ and satisfying the local exponents are obligations.
The number of spaces is not a bound for all solution heights or for
unknown constants in a consumer's exceptional-space descent.

[[../wiki/theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493 consumes this theorem for the number of spaces alone]],
over $\mathbb Q$ with $S=\{\infty,2,3\}$, $R=n+1$, $H^*=1$, $D=1$ and
$\varepsilon=1/200$; its proof page checks each hypothesis against the
statement above.

[[../wiki/theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500 consumes this theorem for the number of spaces alone]],
over $\mathbb Q$ with $S=\{\infty,2,3\}$, $R=n+1$, $H^*=1$, $D=1$ and
$\varepsilon=1/16$, to count the fast crossings of a factor 16 in bit
height on an orbit; its proof page checks each hypothesis against the
statement above.

[[../wiki/theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 consumes this theorem for the number of spaces alone]],
over $\mathbb Q$ with $S=\{\infty,2,3\}$, in every dimension $n$ from 2
to $\lceil r/2\rceil$ for a number $r$ of circuits, with $R=n+1$,
$H^*=1$, $D=1$ and $\varepsilon=1/100$, to count the same crossings
from the deepest half of their runs; its proof page checks each
hypothesis against the statement above.

[[../wiki/theory/g1_tower/L13502_depth_change_deviation_count/_index|L13502 consumes this theorem for the number of spaces alone]],
over $\mathbb Q$ with $S=\{\infty,2,3\}$, in every dimension $n$ from 2
to $k+2$ for a budget $k$, with $R=n+1$, $H^*=1$, $D=1$ and
$\varepsilon=1/400$, to count the changes of depth at which two windows
of a word stay within $k$ deviations of constant words; its proof page
checks each hypothesis against the statement above.

## Coverage and source reduction

**Read status: claims checked; proof not verified.** Journal pp 523–524
(files 11–12), (3.1)–(3.10), and height definitions p 513 and Section 3.1
were compared clause by clause with images. The proof is Section 5,
pp 530–533. Its displayed substitution uses
$\delta=\varepsilon/(n+\varepsilon)$ and
$Q=H(x)^{1+\varepsilon/n}$, with conjugated forms over an extension,
and a form-count bound $6(DR)^2$ in Theorem 2.1. The displayed threshold
and final count comparison on p 533 (file 21) were checked; the full
conversion estimates and long source theorem proof were not verified.
The theorem's parameter $\varepsilon$ cannot simply be substituted for
$\delta$ in the twisted-height count.
