---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/tilted
title: "Tilted variance on four windows"
desc: |
  A change of variance function improves the starting bounds when
  very few inputs fail. The last window uses a profile of radius 14.
tags: []
sources: []
created: 2026-12-20T19:24:20Z
updated: 2026-12-20T19:24:20Z
---

# Tilted variance on four windows

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

At 2,889 trits and 12,958 shortcuts the [integer replay](evidence/util/tilted.cpp) gives
$524611/65536$ bits. At 3,249 trits and 17,298 shortcuts it gives
$785274/65536$ bits. These cells supplement the two starting tables in
[the four-mark prefix replay](quantiles.md).
The quantile transfer is unchanged. The new table contributes
110431 entries to the [six-state comparison](six.md).

## A comparison of two-point distributions

Take the [four-window setup](growth.md), where $p$ is
the proposed success bound, $\alpha=1-p$ is the mean failure weight
and $U_d$ averages failures over $2^{d-5}$ consecutive slots after
rescaling by $2^d$. For $r=0,1,2,3$ put
$$
 D(t)=1+rt,\qquad \phi(t)=t(1-t)/D(t),\qquad V_d=\mathbb E\phi(U_d).
$$
On a window $h\to d$ let $g=g_z$ have the distribution of
$U_h(2^{h-d}(z+j))$ for $j$ uniform on $[0,2^{d-h})$.
The powers of two act by invertible scaling on the ternary group.
Thus $\mathbb Eg=U_d(z)$, and averaging its Jensen gap over $z$
gives $V_d-V_h$. Write $G(s)=F(s)-s$ for a concave expansion gain and
$$
 K(g)=\int_0^1 G(\Pr(g>t))\,dt.
$$
For a fixed mean $x$, inequalities of the form
$$
 \phi(x)-\mathbb E\phi(g)\le c K(g)
$$
follow from the two-point case. Indeed distributions on the finite
support of $g$ with mean $x$ form a polytope with vertices on at most
two points. Any three positive masses admit a small perturbation in
both directions preserving total mass and mean. The left side is
affine in this polytope and the right side is concave.

Suppose $g$ takes values $u<v$ with probability $s$ on $v$.
Set $l=v-u$, so $x=u+sl$. The Jensen gap is
$$
 J=\frac{(1+r)l^2s(1-s)}{D(u)D(v)D(x)},\qquad K(g)=lG(s).
$$
At fixed $s,l$, $J$ is largest at $u=0$. Maximizing the resulting
bound on $J/l$ over $0<l\le1$ gives
$$
 \frac Jl\le s(1-s)
 \begin{cases}
  1/(1+rs)&r\le1,\\
  (1+r)/(r(1+\sqrt s)^2)&r\ge2.
 \end{cases}
$$
For the second line one can maximize over all $l>0$, obtaining
$l=1/(r\sqrt s)$. The [fraction check](evidence/util/tilted.py) compares this upper
bound against $cG(s)$ for the two ordinary binomial profiles.

| $r$ | $c_2$ at width 25, radius 2 | $c_3$ at width 95, radius 4 |
| ---: | ---: | ---: |
| 0 | 1.107 | 1.099 |
| 1 | .601 | .588 |
| 2 | .457 | .445 |
| 3 | .406 | .396 |

On each binomial segment, possibly bisected, round denominators down
using the left endpoint, and check a quadratic at its minimum.

## The last window

Fix $x=\alpha$. The target here is the sharper inequality
$$
 J\le l G(s)\phi(\alpha)/G(\alpha).                         \tag{1}
$$
For fixed $s,x$ the ratio $J/l$ increases with $l$ since its
$l$-dependent part is $l/[D(x-sl)D(x+(1-s)l)]$. When $s\le x$ use
$v=1$. Then $J/(l\phi(x))=s/(xD(u))\le s/x$ and concavity gives (1).
When $s\ge x$ use $u=0$. The needed condition is
$$
 \frac{G(s)}{1-s}\ge
 \frac{G(x)}{1-x}\frac{1+r}{1+rx/s}.                       \tag{2}
$$
For $r=0$ this is again concavity. For positive $r$, use the last
[profile](evidence/util/curves.py) of radius 14 and width $m$
rounded up to a multiple of 64. The following ranges suffice.

| $r$ | minimum $m$ | maximum $x$ denoted $b$ | $w$ |
| ---: | ---: | ---: | ---: |
| 1 | 1152 | 1/8 | 1.07 |
| 2 | 1408 | 1/100 | 2.05 |
| 3 | 1664 | 1/1000 | 3.05 |

Let $P$ be the piecewise linear lower bound on the gain from the
checked profile nodes, with $P(0)=P(1)=0$. In (1) and the right
side of (2), **use $P(x)$ in place of $G(x)$**. The left side still
uses the actual concave gain. For $0<s<.9$ check
$$
 \frac{d\log(P(s)/(1-s))}{d\log s}
 \ge \frac{w\min(b,s)}{s+w\min(b,s)}.
$$
On each segment $P(s)=A+Bs$ the left side is
$s(A+B)/((1-s)(A+Bs))$. If $A\ge0$ it increases, and if $A<0$
it is at least $(A+B)/B$. The first segment gives at least 1.
The [check](evidence/util/tilted.py) uses these lower bounds and the right side
at the left endpoint.

For $x\le s\le .9$ integration gives (2) with $P$ on both sides
and $w$ in place of $r$, since $\min(b,s)\ge x$. This is enough
as $w\ge r$. Beyond $.9$, use that $G(s)/(1-s)$ increases by
concavity and that
$(1+w)/(1+wx/.9)\ge(1+r)/(1+rx)$ for $x\le b$, checked at $b$
after clearing denominators.

In the actual final window $|\mathbb Eg-\alpha|\le e$ with
$e=\min(p,1-p)/65536$, by the complete-period count. If the mean
is too large, multiply $g$ by a constant in $[0,1]$ to correct it.
If too small, do this to $1-g$. Either correction scales $K$ down
by the same constant. The mean absolute change is at most $e$ and
$|\phi'|\le1$, so
$$
 K(g)\ge\frac{P(\alpha)}{\phi(\alpha)}
      (\phi(\alpha)-\mathbb E\phi(g)-e).
$$

## Clocks and recurrence

Use the same aligned carry argument as in
[the four-window proof](growth.md).
In each of the last three rows that proof gives
$\mathbb E_z K(g_z)\le p-Y_i$, where $Y_i$ is the success fraction
from the earlier cell at $n-q,C-d$ reduced by $\epsilon$ times its
smaller tail. This uses the same input digit and averaging conventions.

| Row | $h$ | $d$ | Marks $q$ | Radius | $\epsilon$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | | 26 | 3 | | 0 |
| 2 | 26 | 51 | 5 | 2 | 1/10000 |
| 3 | 51 | 146 | 8 | 4 | 1/300000 |
| 4 | 146 | $d_*$ | 22 | 14 | 1/300000 |

For row 1, $V_{26}\le\mathbb E U_{26}(1-U_{26})\le2.19(p-Y_1)$.
Use [either output digit](growth.md)
with triples below 26 and $W=2^{21}$. The [bitset check](evidence/util/chain.cpp)
returns the worst charge $2+825949389919/4398046511104$.
In the first row one uses the pair argument at length 26, with
$U_{26}$ from the [variance proof](growth.md). The 351 allowance
still applies because the new anchor quotients are also at most 12.
In the later rows the matched high words cancel in the carry
difference. The [header and carry checks](evidence/util/tilted.py)
use $W(q,q-k)+k\le h$ for header width $W$ and radius $k$, and
$(2+2^k(3^q-1)/6)\epsilon^{-1}\le2^{h-5}$.
The middle two comparisons now imply
$$
 V_{146}\le V=2.19(p-Y_1)+c_2(p-Y_2)+c_3(p-Y_3).
$$
By the final comparison a sufficient condition for $p$ is
$$
 \phi(\alpha)>V+e,\qquad
 P(\alpha)(\phi(\alpha)-V-e)>\phi(\alpha)(p-Y_4).
$$
The program multiplies by $1+r\alpha$ and rounds the gain down and
the error up. It selects $r$ using the current upper bound on
$\alpha$ and tests the condition on every accepted improvement.
All products fit signed 128-bit integers, since the scale is
$T=2^{36}$ and the largest products are below $20000T^3$.

On the internal grid, column $n$ at tick $i$ uses clock
$23i+n-n_{\max}$. Padding with $k=0,\ldots,12$ marks in $23+k$
slots is valid by the [header widths](evidence/assets/headers.txt).
Rows 1 to 3 cost one, two and six ticks since their durations
are $23+3$, $46+5$ and $138+8$. For the last choose the
least $d_*=23j+22\ge\lceil1.585n\rceil+21$. The external clocks
still have spacing 31. Round initial clocks up to the internal
grid, then use earlier internal bounds for each external clock,
padding by initial doublings. An empty cell, including any formal
negative time, is assigned zero.
