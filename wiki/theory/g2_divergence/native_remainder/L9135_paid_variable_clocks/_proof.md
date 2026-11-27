---
name: theory/g2_divergence/native_remainder/L9135_paid_variable_clocks/_proof
title: Proof of paid variable clocks and the delay-cone consumer
desc: Native deposits give the exact carry recurrence; positive forcing and a two-sided future delay bound give divergence and bounded discounted depth.
tags: []
sources: []
created: 2026-10-28T04:18:10Z
updated: 2026-10-28T04:18:10Z
---

# Proof of paid variable clocks and the delay-cone consumer

## Source, parity and intercepts

The deposits of $M_0=1101110$ and $M_1=1110110$ are 172 and 136.
Their initial residues modulo 128 are respectively 92 and 40. Thus

$$
128z_{i+1}=243z_i+172-36s_i,\qquad
R_0=\frac{13z_0-(172-36s_0)}{128}.
$$

At the least positive residues, $R_0$ is 8 and 3, respectively. Each
further lift of $z_0$ by 128 increases $R_0$ by 13. Therefore $R_0$ is
an integer with $3\le R_0<z_0$. The original integer $m=R_0-1$ is
positive and smaller than $z_0-1$.

Subtracting successive source recurrences gives

$$
128R_{i+1}=243R_i+D_i,\qquad
D_i=172-36(2s_i-s_{i+1})\in\{100,136,172,208\}.
$$

Now fix $Z(0)=R_0$ once and use only its literal future. Every positive
ordinary orbit has infinitely many ones and zeros, as proved in
[[theory/g2_divergence/native_remainder/L9134_zero_event_dilation/_proof|the depth and clock preliminaries]].
Both quota clocks therefore exist. If an actual output return is
$Z'=(3^oZ+E)/2^\ell$, substitution of $Z=aR+b$ gives exactly

$$
a'=a3^{o-5}2^{7-\ell},\qquad
b'=\frac{3^o b+E}{2^\ell}-\frac{a'D}{128}.
$$

At the five-one clock $o=5$, so $a_i=2^{7i-\tau_i}$. At the two-zero
clock $o=\ell-2$, so $a_i=(3/2)^{\sigma_i-7i}$. Parity legality is
automatic because each word is read from $S^t(R_0)$, not prescribed
independently. No existence of an infinite integer is inferred from
compatible finite CRT sources.

There is also a useful exact bound on the intercept. Put
$\lambda=243/128$ and $\mu(t)=3^{O(t)}/2^t$. Iteration gives

$$
Z(t)=\mu(t)(R_0+J(t)),\qquad
J(t)=\sum_{j<t:\ e_j=0}\frac{2^j}{3^{O(j)}}\ge0,
$$

$$
R_i=\lambda^i(R_0+U_i),\qquad
U_i=\sum_{j<i}\frac{D_j}{128\lambda^{j+1}},\qquad
0\le U_i\le\frac{208}{115}.
$$

At either clock $t_i$, $a_i=\mu(t_i)/\lambda^i$ and

$$
b_i=\mu(t_i)(J(t_i)-U_i)\ge-\frac{208}{115}\mu(t_i).
$$

The positive forcing gives $Z(t)\ge\mu(t)R_0$. This does not by itself
make $\mu$ unbounded.

## Conditional delay cone

Put $h=5\log_2(3)-7$. The hypotheses give, at any $i\in I$,

$$
\frac{\mu(\tau_{i+k})}{\mu(\tau_i)}
=\frac{243^k}{2^{\tau_{i+k}-\tau_i}}
\ge2^{-C}\left(\frac{243}{2^{7+\beta}}\right)^k\longrightarrow\infty.
$$

The positive actual output is unbounded and hence divergent: a repeated
integer would make its future periodic, while a nonrepeating positive
integer orbit eventually leaves each finite set.

Fix $i\in I$ and any native time $u\ge\tau_i$. Let $r=v_2(Z(u))$
be the following odd-run length. If $r>9$, let $a,b$ be the first and
last five-one clock boundaries strictly after the run starts and at or
before it ends. The two edge pieces have at most 5 and 4 letters, so

$$
r\le5(b-a)+9,\qquad
\eta_b-\eta_a=-2(b-a),\qquad
5(a-i)\le u-\tau_i+5.
$$

Apply the lower cone bound at $b$ and the upper one at $a$, both relative
to $i$, to get $2(b-a)\le\beta(a-i)+B+C$. Writing $v=u-\tau_i$,

$$
3r-2v\le(3\beta/2-2)v+27+\frac{15}{2}(\beta+B+C).
$$

The same final constant bounds $3r-2v$ when $r\le9$. Since
$\beta<h<4/3$ (use $3^3<2^5$), this bounds the complete future
discounted depth at every $\tau_i$, $i\in I$, by

$$
\left\lceil27+\frac{15}{2}(\beta+B+C)\right\rceil.
$$

The bounded-discounted-depth lemma in
[[theory/g2_divergence/native_remainder/L9134_zero_event_dilation/_proof|L9134]]
gives cofinal bounded-depth pd times. Absolute delay need not be bounded.
A critical upper bound $hk+C-g(k)$ with $g(k)\to\infty$ also suffices
for growth, retaining the same depth argument with $\beta=h$.

## Scope of the arithmetic

For $3x-1$, the shifted forcing is negative. Its shifted cycle $4,6,9$
satisfies the delay cone with $\beta=1/2$, but its growing homogeneous
product is cancelled by that forcing. Thus the plus sign is load-bearing.
For $5x+1$, the integral shift is $z=3x+1$ and the analogous proposed
binary remainder has leading coefficient $256-5^5<0$, in place of
$256-3^5=13>0$. Neither control receives a smaller positive divergent
source from this proof.
