---
name: theory/models_computation/burst_compression/L4481_same_degree_mod2_lifting/_refutation
title: "A tagged relation modulo two need not lift at the same degree: argument"
desc: "A three-row exponent matrix has a tagged degree-four kernel over F2 but no nonzero degree-four rational kernel; degree five repairs it."
tags: []
sources: []
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:40:00Z
---

# A tagged relation modulo two need not lift at the same degree: argument

***

Take $n=3$, $M=54$, $L=4$, and local bits $001000100$ on
$[M-6,M+3)$. The exponent matrix on coordinates $1,\ldots,6$ is

$$\begin{pmatrix}0&1&3&6&9&14\\1&0&1&3&6&9\\2&1&0&1&3&6\end{pmatrix}.$$

Over $\mathbb F_2[Y]$ the vector

$$(Y^3,\ Y^2+Y^3,\ Y+Y^3,\ 1+Y^4,\ Y,\ 0)$$

satisfies all three equations and has tag $R_4(0)=1$. Expanding the
degree-four equations gives a matrix with 30 columns, rank 30 over
$\mathbb Q$ and rank 29 over $\mathbb F_2$. Its rational kernel is
zero, so no nonzero integral relation of that degree exists.

The exact checker reconstructs this matrix from the nine bits; it does
not take either rank from a cached report. A degree-five integral repair,
listed in coordinates $1,\ldots,6$, is

$$\begin{aligned}
R_1&=-Y^3+2Y^4,\\
R_2&=Y^2-Y^3-2Y^5,\\
R_3&=-Y+Y^3,\\
R_4&=1+2Y^3+Y^4,\\
R_5&=-2-Y,\qquad R_6=0.
\end{aligned}$$

Direct multiplication gives zero, and its tail tag is one. The retained
coefficient vector in the evidence is checked independently against all
expanded equations. The counterexample refutes same-degree lifting; it
does not refute one-degree padding, a larger-degree lift, or the
cofinal terminal-height supplier. No uniform padding theorem follows
from this repair.

The phenomenon occurs before specialization and does not distinguish
the signed or multiplier-five controls. It supplies no orbit witness.
