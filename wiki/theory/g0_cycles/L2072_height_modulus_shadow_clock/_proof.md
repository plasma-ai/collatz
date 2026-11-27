---
name: theory/g0_cycles/L2072_height_modulus_shadow_clock/_proof
desc: "Proof of L2072: an odd affine numerator fixes the separation clock; Euclidean division gives the surviving two-coordinate recurrence."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:12:26Z
---

# theory/g0_cycles/L2072_height_modulus_shadow_clock/_proof

[[theory/g0_cycles/L2072_height_modulus_shadow_clock/_index|Claim]]

***

## Exact separation time

For a common prefix of length $j$ and exponent total $A_j$, let $R_j$
be its usual affine word numerator, with $R_0=0$ and
$R_{j+1}=3R_j+2^{A_j}$. Subtract the recurrences with forcings
$B-1$ and $-1$:

$$z_j-x_j=\frac{BR_j}{2^{A_j}}. \tag{1}$$

For $j>0$, $R_j$ is odd. Both states are odd integers, so their difference
is even and (1) forces $A_j<o$. The next numerators differ by

$$3(z_j-x_j)+B=2^{o-A_j}(3R_j+2^{A_j}). \tag{2}$$

For $j>0$ the expression in parentheses is odd; for $j=0$ the
difference is $B$. In either case its valuation is exactly
$h=o-A_j$. If the actual next exponent $\alpha$ is below $h$, both
numerators have valuation $\alpha$. If $\alpha>h$, the minus shadow
has exponent $h$. If $\alpha=h$, the minus shadow has exponent
strictly greater than $h$. This proves the exact first-disagreement rule.
Restarting shadows cannot provide one common itinerary across the joins.

## The required large event lies beyond the common prefix

Suppose $z_0<(B-1)/2$. Before disagreement, $j\le A_j\le o-1$.
Each actual exponent is at least one, giving

$$z_j\le(3/2)^j(z_0+B-1)-(B-1)<3^o-B+1. \tag{3}$$

An event with $\alpha\ge o+1$ and $z'>(B-1)/3$ would require

$$z>K(B):=\frac{(2B-3)(B-1)}9. \tag{4}$$

For $o\ge6$, $3^o-B+1<K(B)$. This is equivalent to
$9\cdot3^o<2B^2+4B-6$. It holds at $o=6$ and follows inductively
because

$$[2(2B)^2+4(2B)-6]-3[2B^2+4B-6]
=2B^2-4B+12>0.$$

Thus no event satisfying (4) can occur while the independent shadow
still shares the actual itinerary, including the input to the first
disagreeing edge.

## Exact high and low parts

Write $z=Bq+u$, where $0<u<B$ is odd, and write
$3u-1=B\kappa+s$ with $\kappa\in\{0,1,2\}$ and $0\le s<B$.
Then

$$3z+B-1=B(3q+\kappa+1)+s.$$

If $\alpha<o$, then $s\ne0$ and $\nu_2(s)=\alpha$. Euclidean division gives

$$q'=\left\lfloor\frac{3q+\kappa+1}{2^\alpha}\right\rfloor,$$
$$u'=2^{o-\alpha}((3q+\kappa+1)\bmod2^\alpha)+s/2^\alpha. \tag{5}$$

If $\alpha\ge o$, then $s=0$ and

$$z'=\operatorname{oddpart}(3q+\kappa+1),\qquad
\alpha=o+\nu_2(3q+\kappa+1). \tag{6}$$

For odd $o$, the zero residue has $u=(B+1)/3,\kappa=1$.
If moreover $\alpha\ge o+1$, then $q=2m$ and

$$z'=\operatorname{oddpart}(3m+1),\qquad
\alpha=o+1+\nu_2(3m+1). \tag{7}$$

At $\alpha=o+1$, $m$ is even; this is not a step from an odd
Syracuse input. For even $o$, the zero residue has
$u=(2B+1)/3,\kappa=2$, and

$$z'=3\operatorname{oddpart}(q+1),\qquad
\alpha=o+\nu_2(q+1). \tag{8}$$

In (8), $\alpha\ge o+1$ requires $q$ odd. No recurrence joining
successive high events is supplied by these local formulas.

The two states $z=33,57$ at $B=32$ both have $q=1,\alpha=1$.
Their successors are $65,101$, with high parts $2,3$. Thus even retaining
the current exponent does not make $q$ autonomous.

## A parameterized first test

For every odd $o\ge3$, take $d=B-1$ and the seed $v=(B-5)/3$.
Its initial negative magnitude is $\operatorname{oddpart}(d-3v)=1$,
while the independent minus shadow stays at one.
For $0\le j\le o-1$ the actual states are

$$z_j=3^j2^{o-j}-B+1.$$

The first $o-1$ exponents are one; the next is three, while the shadow's
exponent remains one. In particular $z_{o-1}/B$ is unbounded with $o$.
This illustrates the exact clock obstruction rather than extending the
shadow past it. The formulas and both named large-excursion examples are
replayed in the retained evidence.
