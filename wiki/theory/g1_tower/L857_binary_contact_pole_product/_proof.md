---
name: theory/g1_tower/L857_binary_contact_pole_product/_proof
desc: |
  Exact Hankel determinant propagation, dyadic row divisibility, and
  the same-modulus consequence of the resulting pole-product bound.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# theory/g1_tower/L857_binary_contact_pole_product/_proof

This is an author-recorded proof by Plasma AI of
[[theory/g1_tower/L857_binary_contact_pole_product/_index|L857]].
It uses no other corpus claim or computational result as a premise.

## Hankel matrices after the transient

Write

$$
\frac{P(z)}{Q(z)}=\sum_{i\ge0}f_i z^i,
\qquad Q(z)=\sum_{j=0}^h q_jz^j.
$$

Contact and $q_0\ne0$ imply $f_i=c_i$ for $i<K$. The coefficient
recurrence holds whenever its index exceeds $p$:

$$
q_0 f_{n+h}+q_1 f_{n+h-1}+\cdots+q_h f_n=0
\qquad(n\ge t).
$$

For every $n\ge t$, set

$$
H_n=(f_{n+i+j})_{0\le i,j<h}.
$$

These matrices are nonsingular. To see this, suppose $H_nu=0$ for a
nonzero vector $u=(u_0,\ldots,u_{h-1})$ and define
$g_s=\sum_{j<h}u_jf_{n+s+j}$. Its first $h$ terms vanish. Since
$n+h>p$, it obeys the same recurrence of order $h$ for every $s\ge0$;
therefore all $g_s$ vanish. Taking the largest index with $u_j\ne0$
gives a recurrence of order at most $h-1$ for the tail $(f_{n+s})_{s\ge0}$.
Its generating function would have a denominator of degree at most
$h-1$. But

$$
\sum_{s\ge0}f_{n+s}z^s
=z^{-n}\left(\frac P Q-\sum_{i<n}f_i z^i\right)
$$

retains every zero of $Q$ as a pole, with its multiplicity: each such
zero is nonzero, and the numerator obtained by subtracting the
polynomial is still nonzero there. Coprimality gives the contradiction.

Shifting the columns of $H_n$ uses a companion matrix whose determinant
is $(-1)^h q_h/q_0$. Consequently

$$
\frac{|\det H_{t+m}|}{|\det H_t|}
=\left|\frac{q_h}{q_0}\right|^m. \tag{1}
$$

The largest coefficient index used in these two matrices is
$t+m+2h-2=K-1$, so both matrices consist entirely of binary-prefix
coefficients.

## Lower and upper determinant bounds

For either allowed starting index $n$, divide row $i$ of $H_n$ by
$c_{n+i}$. Every resulting entry is a positive integer, because
$c_{n+i+j}/c_{n+i}$ is a power of two. The determinant is nonzero,
and hence

$$
\prod_{i<h}c_{n+i}\le |\det H_n|. \tag{2}
$$

After also dividing column $j$ by $2^j$, every entry has absolute
value at most one. Hadamard's determinant inequality gives

$$
|\det H_n|
\le \left(\prod_{i<h}c_{n+i}\right)
   2^{h(h-1)/2}h^{h/2}. \tag{3}
$$

The quotient of the row products at $t+m$ and $t$ lies between
$1$ and $2^{mh}$. Applying (2) and (3) to (1), in both directions,
therefore gives

$$
2^{-h(h-1)/2}h^{-h/2}
\le \left|\frac{q_h}{q_0}\right|^m
\le 2^{mh+h(h-1)/2}h^{h/2}. \tag{4}
$$

Let $\lambda_j=1/\zeta_j$. The product formula for $Q$ gives
$|q_h/q_0|=\prod_j|\lambda_j|$, including multiplicities. Taking
the $1/(mh)$ power in (4) gives

$$
2^{-\eta}
\le\left(\prod_j|\lambda_j|\right)^{1/h}
\le2^{1+\eta},
\qquad \eta=\frac{h-1+\log_2h}{2m}.
$$

Taking reciprocals proves the pole-product bound.

## Poles of one modulus

Suppose every pole has modulus $\rho$, and put
$\delta=\max(p,h)$. The definition of $t$ gives
$t+2h-1\le2\delta$, so $m\ge K-2\delta$.
If $\delta\ge2^{24}$ and
$K\ge(\delta/8)\log_2\delta$, then $m\ge\delta$.
For $h\ge1$ one has $h-1+\log_2h\le3h/2$, and hence
$\eta\le3/4$. Thus

$$
\rho\ge2^{-7/4}>\frac9{32}>\frac{17}{64}
\ge\frac14+\delta^{-1/4}.
$$

The first strict numerical comparison follows from
$2>(9/8)^4$; the last comparison follows from
$\delta^{-1/4}\le1/64$. This proves the claimed eventual consequence.
The threshold is not asserted to be optimal.

The proof controls a product for general $Q$. It contains no inference
from a product bound to a minimum modulus when the pole moduli differ.
