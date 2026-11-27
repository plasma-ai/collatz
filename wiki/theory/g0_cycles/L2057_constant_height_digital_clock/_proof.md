---
name: theory/g0_cycles/L2057_constant_height_digital_clock/_proof
desc: "Proof of L2057: Exact digital clocks and affine blocks for a positive constant-height ordinary source."
tags: []
sources: []
created: 2026-10-26T13:00:00Z
updated: 2026-10-26T13:00:00Z
---

# theory/g0_cycles/L2057_constant_height_digital_clock/_proof

***

## Coordinates and literal equations

For a word $v=(v_0,\ldots,v_{n-1})$, define

$$\rho(v)=\sum_{j=0}^{n-1}3^{n-1-j}2^{v_0+\cdots+v_{j-1}}.$$

In the normalization of L2051, the ordinary pair is oriented so that a
normal letter $\alpha$ applies $(3x+1)/2^\alpha$ to both members. At a
reversal $r\ge H+1$, the exponent on $X$ is $r+H$, that on $Y$ is
$r-H$, and the resulting pair is interchanged. Thus $k$ is odd and

$$2^{A-H}X'=3^nY+R,\qquad 2^{A+H}Y'=3^nX+R.$$

Adding and subtracting gives the asserted $S,U$ equations. The last
letter does not occur in $R$. For $j<n$, the total of the letters
following its partial sum is at least $n-j+H$. Consequently

$$R\le 2^{A-H-n}\sum_{j<n}3^{n-1-j}2^j
 =2^{A-H-n}(3^n-2^n)<2^{A-H-n}3^n.$$

All normalized letters are positive and every reversal adds at least
$H$ to their lower bound of one, giving $a\ge t+kH$. For an integral
positive ordinary source, multiplying its $2t$ equations gives
$2^{2a}=\prod(3+1/x_i)\le4^{2t}$. Equality would force every
$x_i=1$, hence $H=0$. Therefore $a<2t$.

## Exact clock

Here $W=B(Y+1)-(X+1)$ is a recentred coordinate; it is not the older
signed difference divided by a power of three. If the next $m$ letters
are normal ones, both $X+1$ and $Y+1$ multiply by $(3/2)^m$.
At the following edge, $X$ has exponent at least two. Its odd successor
forces $X\equiv1\pmod4$, so $v_2(X+1)=1$ at that endpoint. The
companion has $v_2(Y+1)\ge1$. Pulling back gives valuations $m+1$
and at least $m+1$, respectively. Since $H\ge1$, multiplying the latter
by $B$ prevents cancellation, and $v_2(W)=m+1$.

This valuation argument also holds for the actual odd-denominator
rational source. Only ordinary integrality supplies the real lower bound
$|W|\ge2^{m+1}$. No rational magnitude bound follows just from $v_2$.

Direct substitution gives

$$W'=\frac{3W+c(2^\alpha-2)}{2^\alpha}\quad\text{(normal)},$$
$$W'=\frac{c(2^r+2)-3W}{2^r}\quad\text{(reversal)}.$$

An anchor-to-anchor segment contains one reversal, hence has negative
slope. An odd cyclic list of nonzero signs has an equal-sign edge.
For $W'=\mu+\lambda W$, $\lambda<0$, such an edge has the sign
of $\mu$ and $|W'|<|\mu|$. If every offset is positive, a negative
input always has positive output, so the equal-sign edge is positive.
There is no assertion that arbitrary anchor offsets are positive.

## Controls and scope

For multiplier $M$ and forcing $d$, the block equations become
$U'=(dcR_M-M^nU)/2^A$ and
$S'=(M^nS+d(B+1)R_M)/2^A$. Changing forcing changes the small
intervals used by later arguments. The strict bound $a<2t$ uses positive
ordinary integers with literal forcing one. The evidence derives the
$3x-1$ cycles through $5,17$, the $5x+1$ cycles through $13,17$, and
the negative $3x+1$ cycles through $-1,-5,-17$ from these affine equations.
They are not excluded by the present hypotheses.
