---
name: theory/g1_tower/L3494_body_potential_not_monotone/_refutation
title: One added equation can decrease the normalized body certificate — counterexample
desc: |
  Complete author-recorded argument with explicit hypotheses and scope.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# One added equation can decrease the normalized body certificate — counterexample

Use the formal word formed from blocks

$$
1^{4s}\,0\,(10)^{b_s},\qquad b_s=3s-\lceil\sqrt{s}\rceil,\quad s\ge1.
$$

Its filler depths are at most one. The next anchor dominates every filler position because the conservative discounted depth bound is
$12(s+1)-2(1+2b_s)=10+4\lceil\sqrt{s}\rceil>3$.
A pd point in a main run with remaining depth $a$ must satisfy
$5a\ge10+4\lceil\sqrt{s}\rceil$. Anchor times grow quadratically and depths linearly, so future discounted maxima are finite and attained. Hence this formal word satisfies H1. Its infinite integer realizability is not assumed.

The relevant coefficients are $f=q^4+2q^5+4q^6\pmod {q^{11}}$. Its first fourteen parity bits, $11110101011111$, are realized by the positive seed $15663$. Take $L=4$ and compare $M=9,10$. Put $u=A_{1,0}$, $v=C_0$. Through degree nine the full equations give

$$
A_1=(u,-2u,0,8u,2v-16u),\quad C_1=-v/2,
\quad E=(-91u+32v,16u).
$$

The free coordinates $C_2,C_3$ have zero image and have cost-minimizing values zero. Therefore the exact quotient cost on this two-dimensional image is

$$
W_9=381|u|+32|v-8u|+108|v|.
$$

The next equation forces $C_2=-32u-3v/4$, leaving $C_3$ free, so

$$
W_{10}=W_9+9|128u+3v|.
$$

The unit balls have vertices on the rays $(0,1),(1,0),(1,8)$ and, at $M=10$, $(3,-128)$, together with their negatives. Dividing each ray by its displayed norm and mapping by $E$ gives exactly

$$
A_9=\frac{384256}{27757275},\qquad
A_{10}=\frac{67507883008}{15481421535489}.
$$

For integer coefficients $v\in2\mathbb Z$ at $M=9$ and $v\in4\mathbb Z$ at $M=10$. Thus actual image bases are $(-91,16),(64,0)$ and $(-91,16),(128,0)$, of determinants $2^{10}$ and $2^{11}$. They have no common coordinate content and no odd index. The word agrees with $\alpha=15664\pmod {2^{14}}$. Evaluating these bases certifies actual common orders $10,11$. Hence both are canonical and retaining the maximum order changes nothing.

The exact forbidden minima are $R_9=10228$, attained at $(4,-192)$, and $R_{10}=49940$, attained at $(8,-384)$. In each case $R_M^2>4D_M/A_M$. The executable evidence enumerates the break-ray polygons and applies the convex progression formula of [[theory/g1_tower/L3491_quotient_body_certificate/_index|L3491]] to every forbidden ray. The independent two-variable polygon construction agrees vertex for vertex with full-kernel enumeration. Since $F_4=16/81$ is unchanged,

$$
\frac{S_{4,10}^2}{S_{4,9}^2}
=\frac{53623937537800}{85119464193293}<1.
$$

This refutes the displayed universal monotonicity assertion. It does not refute a cumulative block inequality. A further equation decreases the scalar again; a separate small window $(7,19)\to(7,20)$ loses more than six bits with common order fixed. These are finite tests, not a claim about all windows.
