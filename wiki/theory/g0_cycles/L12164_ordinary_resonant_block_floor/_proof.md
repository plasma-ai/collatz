---
name: theory/g0_cycles/L12164_ordinary_resonant_block_floor/_proof
desc: "Ordinary CRT minima bound every product correction; exact logarithm enclosures and Farey adjacency determine the first possible resonant denominator."
tags: []
sources: []
created: 2026-10-29T09:05:00Z
updated: 2026-10-29T09:05:00Z
---

# theory/g0_cycles/L12164_ordinary_resonant_block_floor/_proof

***

Put $M_0=3^{21}$ and $g=1004872583$. Ordinary transport gives
$v_2(N_j)=l_j$. Reducing the predecessor equation modulo $M_0$ gives

$$
N_j\equiv g2^{-36}\equiv16\cdot251^{-1}\pmod {M_0},
$$

where $251g=2^{40}-3^{25}$. Thus every boundary has the same
inverse residue $r=7668147368$.

For the current label l define least nonnegative residues

$$
\begin{aligned}
b_l&=2^{36+l},\\
n_l&=[-2^lg3^{-21-l}]_{b_l},\\
A_l&=n_l+b_l[(r-n_l)b_l^{-1}]_{M_0}.
\end{aligned}
$$

Forward divisibility and the predecessor residue put every positive
ordinary N in $A_l+M_0b_l\mathbb Z_{\ge0}$. Here $A_l>0$,
since r is nonzero. Direct exact comparison for $0\le l\le63$ gives

$$
\max_l\frac{g2^l}{3^{21+l}A_l}
=\frac{g}{3^{21}\cdot352458560075647498787}
=\frac{1004872583}{3686841027812067236235534064761}=C,
$$

attained at l=0. For every $l\ge64$, $N\ge2^l$ bounds the same
correction by $g/(3^{21}3^l)$, already smaller than C at l=64.
This is the complete unbounded-label reduction, not an alphabet cutoff.

Multiplying the source recurrences around the cycle yields

$$
\Delta=a\log2-t\log3
=\sum_j\log\left(1+\frac{g2^{l_j}}{3^{21+l_j}N_j}\right),
\qquad0<\Delta/J<C.                                    \tag{1}
$$

The inequality is strict even at a maximizing CRT minimum because
$\log(1+x)<x$ for $x>0$.

For $L_f=4J+Rk$, with $R=1398020$ and $k\ge1$, write
$c_0=40\log2-25\log3$ and $d_0=\log3-\log2$. Then (1) is

$$
0<c_0-R(k/J)d_0<C.                                     \tag{2}
$$

To certify the resulting interval for k/J, use 160 terms of

$$
\log\frac{1+z}{1-z}
=2\sum_{j=0}^{159}\frac{z^{2j+1}}{2j+1}+E_z,
\qquad0<E_z<\frac{2z^{321}}{321(1-z^2)}
$$

at $z=1/3$ and $z=1/2$. All endpoints are rational. Interval
arithmetic with positive $d_0$ encloses (2). Accelerated Stern-Brocot
steps find the bounding fractions

$$
\frac{17872899}{38879510080606}
<\frac{k}{J}<
\frac{3971491}{8639316115955}.
$$

Their cross-determinant is one. Every reduced fraction strictly between
them has denominator at least the sum of their denominators, namely
47518826196561. Their mediant

$$
\frac{21844390}{47518826196561}
$$

lies even in the smaller certified interval obtained from the opposite
logarithm endpoints. It is therefore the exact first rational candidate
for (2), and its denominator is odd. A nonreduced k/J only has larger
denominator. This proves the necessary J bound.

The evidence checks all CRT residues, the tail comparison, rational
enclosure, every Farey adjacency and the displayed witness. It does
not construct a source at the mediant. The gap at unbounded J remains:
the product condition is necessary but does not pay cyclic ordinary
admission or choose a target. Both residues above belong to one ordinary
source; applying the conclusion to rational full-U controls would omit
its integrality premise.
