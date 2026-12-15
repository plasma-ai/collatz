---
name: theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/_proof
desc: |
  Bound the product for distinct odd departures by splitting at
  the first small input. A repeated lap and a growing sequence
  of inverse steps give unbounded ratios on a cycle.
tags: []
sources: []
created: 2026-12-15T07:01:37Z
updated: 2026-12-15T07:01:37Z
---

# theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/_proof

[[theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/_index|..]]

***

Use the notation of the [[theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/_index|statement]]. All logarithms in this proof are natural.

## Synchronized meetings

Write
$$
 P_t(x)=\prod_{\substack{0\le i<t\\ T^i x\ {\rm odd}}}
 \left(1+\frac1{3T^i x}\right)
 =\frac{2^t T^t x}{3^{a_t(x)}x}.
$$
At a meeting as above, $z/m=P_t(m)/P_t(z)$. If $w$ is off every
cycle, no state on the path from $m$ has repeated and none has been
one. The distinct departure bound below gives $P_t(m)<2$, a
contradiction. This argument applies at $w$ even if $w$ is even.

Conversely choose an odd site $q$ on the cycle. Every cycle contains
an odd site since halving strictly decreases a positive even number.
Also $3\nmid q$ since an odd step produces a unit modulo three and
halving preserves units. A lap from $q$ takes $d$ steps with $p>0$
odd departures. Its product is $U=2^d/3^p$, so
$1<U\le(4/3)^p$ and $d\le2p$.

Work backwards from $q$ for $rp$ odd returns. At each odd unit $v$
choose $g\ge3$ with $2^gv\equiv4\pmod9$. Such a choice exists
since two generates the units modulo nine. The new odd unit
$(2^gv-1)/3$ exceeds $2v$ and reaches $v$ in $g$ steps with
one odd departure. Let $z$ be the resulting start and $H$ the
sum of these gaps. Then $H\ge3rp$ and
$$
 \log P_H(z)<\sum_{i=1}^{rp}\frac1{3\cdot2^i q}<\frac1{3q}.
$$
Start $m=2^{H-rd}q$ with the initial halvings followed by $r$ laps.
At time $H$ the two paths agree at $q$ with $rp$ odd departures.
The ratio $z/m$ is $U^r/P_H(z)$, which tends to infinity. Choose $r$
large enough and continue together to $w$.

## Product over distinct odd departures

Take every odd input of the segment, including the initial site
if odd and excluding the terminal site. Assume the listed inputs
are distinct and greater than one. There is no condition on the
terminal site. We bound the product of their factors by $39/20$.
Both finite checks below are in the
[[theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/evidence/_index|evidence]].
Put
$B=2^{24}$. Split immediately before the first odd departure below
$B$, with the second part empty if there is none.

**Part starting below $B$.** Put $D(1)=2^{30}$. For odd $1<x<B$
in increasing order, follow the odd returns to the first odd $v<x$.
If there are $n$ odd departures and $h$ steps, set
$$
 D(x)=\left\lceil\frac{D(v)v2^h}{3^nx}\right\rceil.
$$
The first finite check is termination throughout this range and
$1000D(x)<1254\cdot2^{30}$ for every entry. Induction using the
product identity proves arrival at one and bounds the product to
that arrival by $D(x)/2^{30}$. This allows excursions above $B$.
The list omits departures from one, so its second part costs less
than $1.254$.

**Part above $B$.** Remove an initial multiple of three if present
at cost at most $1/(3B)$ in log product. All remaining odd inputs
are units modulo three. Let $W(x)$ count these inputs at most $x$.
By integrating separately for each input, their log product is at
most
$$
 \int_B^\infty \frac{W(x)}{3x^2}\,dx.
$$
Whenever we use images at odd depth $j$, discard the last $j$
listed inputs, or all if fewer. Every image then lies in the
list and these images are distinct. For fixed shortcut time $k$
discarding the last $k$ odd inputs likewise gives distinct images
within the path through the last listed odd input. A repeated even
site there would repeat the next odd site.

**Finite integral.** Use the ordered grid $u2^a$ for $32\le u\le63$,
$19\le a\le506$, followed by $2^{512}$. At each point $x$ start
with the bound $w(x)=F(x)-F(B)$, where
$F(x)=\lfloor(x+5)/6\rfloor+\lfloor(x+1)/6\rfloor$ counts odd units.
For $m=\lfloor\log_2 x\rfloor$, use $m-7\le t\le m+1$ and
$7\le j\le\lfloor2t/3\rfloor$ with $3^j<2^t$. Put
$$
 L=\left\lfloor 3^j x(1+1024/B)2^{-t}\right\rfloor.
$$
If the first grid point $y\ge L$ precedes $x$, another upper bound on $W(x)$ is
$$
 j+w(y)+\min(E_1,E_2).
$$
Take minima with any of these bounds. Define $C(t,j)$ as the number
of length $t$ binary words beginning with one and having more than
$j$ ones. Set $M(d,t)=\lceil2\lceil d/2^t\rceil/3\rceil$. Then
$$
 \begin{aligned}
 E_1&=C(t,j)M(x-B,t),\\
 E_2&=C(t-6,j)M(x-B,t-6)\\
    &\quad+\sum_{h=t-6}^{t-1}
       (C(h,j-1)-C(h,j))
       M(x-\max(B,\lfloor x2^{h-t}\rfloor),h+1).
 \end{aligned}
$$
Indeed each parity word fixes at most one residue modulo $2^t$,
since differences lose one factor of two per shared parity.
In an interval of $d$ integers at most $\lceil d/2^t\rceil$
consecutive terms of that progression occur. At most $M(d,t)$
are units modulo three.

Let $h$ be the shortcut time of the $j$th odd return from a retained
input $v$. The image is at most $3^j v(1+1024/B)2^{-h}$, since
$(1+1/(3B))^{513}\le1+1024/B$ and $j\le513$. Thus $h\ge t$
puts the image in $W(L)$. Counting every $h<t$ by parity words
gives $E_1$. For $E_2$ count $h<t-6$ first. At each later $h<t$
there are exactly $j$ ones before $h$ and a one at $h$. The image
is still in $W(L)$ if $v\le x2^{h-t}$, giving the stated shorter
interval. A candidate bound can always be omitted. The computation
keeps the smallest bound among those it tries. In both bounds all images charged to $W(L)$ use the same
odd depth. The second finite check is that over successive grid
points $x<y$,
$$
 \sum_{x,y}\left\lceil\frac{10^{10} w(y)(y-x)}{3xy}\right\rceil
 \le4368996255.
$$
Monotonicity of $W$ gives the integral bound after division by
$10^{10}$.

**Infinite integral.** Put $\rho=42/43$. For $2^{k-1}<x\le2^k$
with $k\ge513$, discard the last $k$ odd inputs. For the rest,
if a word of length $k$ has $s<39k/64$ odd inputs, its image is
at most $(3+1/B)^s x/2^k<(2\rho)^k$. Count these by distinct
images. For $s\ge39k/64$ count distinct words, since all starts
are in $(B,2^k]$. Weighting words by $(3/2)^s$ gives at most
$(5/2)^k(3/2)^{-39k/64}<(2\rho)^k$ such words. These estimates use
$$
 (3+1/B)^{39}<(2\rho)^{64},\qquad
 (5/4)^{64}<\rho^{64}(3/2)^{39}.
$$
Consequently $W(x)\le k+2(2\rho)^k$. This bounds the full integral
above the grid, including the contribution of smaller inputs, by
$$
 \sum_{k\ge513}\frac{k+2(2\rho)^k}{3\cdot2^k}
 =\frac{514}{3\cdot2^{512}}+28\rho^{512}<29\rho^{512}.
$$
Adding the discarded input, the log product above $B$ is at most
$$
 \frac1{3B}+\frac{4368996255}{10^{10}}+29\rho^{512}<0.438.
$$
For $u=0.438$, the degree six exponential sum plus
$u^7/(7!(1-u/8))$ is below $1.55$. The full product is below
$1.55\cdot1.254<39/20<2$.
