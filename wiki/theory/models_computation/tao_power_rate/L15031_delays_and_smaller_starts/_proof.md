---
name: theory/models_computation/tao_power_rate/L15031_delays_and_smaller_starts/_proof
desc: |
  Join the two paths along a decreasing chain and compress
  equal dates. Apply the image bound on an enlarged horizon.
tags: []
sources: []
created: 2026-12-24T18:00:44Z
updated: 2026-12-24T18:00:44Z
---

# theory/models_computation/tao_power_rate/L15031_delays_and_smaller_starts/_proof

***

For [[theory/models_computation/tao_power_rate/L15031_delays_and_smaller_starts/_index|L15031]]
compute the thresholds using tails with $t(x)>N$ by the
moment integral. On the set with no descent, starts in
$[2^m,2^{m+1})$ have $J_m(x)\ge m\log_3 2-O(1)$ by the
affine estimate. The parity bijection gives a power saving
in their count. For these starts or heads at $u=1$, and all
starts at $u>1$, discard $x>X=N^C$ at cost $O(N^{-K})$ for
any fixed $K$ by choosing $C$ large. Passing from each late
start to a head as in L15027 loses $O(\ln N)$ steps and
costs reciprocal mass $O(1/z)$ per head $z$ per octave by
`landing_finite_count` and the nonunit assignment. This gives
the lower bound $a$ for the threshold at $u=1$.

In the other direction, from a late start through $X$ choose
the least smaller meeting partner within the time bound and
repeat until none exists. All witness sites are at least the
smaller endpoint, since any smaller site would be eligible.
For $G=\max_{x\le2X}g(x)$ and both endpoints $w>y$ in an
octave $[U,2U)$ the product formula gives
$$
 |\ln(w/y)-i\ln2+j\ln3|\le2G/(3U)
$$
with $i,j$ the two differences of dates and odd counts.
For $(i,j)\ne(0,0)$ the form has absolute value $\gg G^{-B}$
by `lem_irrationality_log3_2`. If $U$ exceeds a large multiple
of $G^{B+1}$, there are $O(G^B)$ such decreases. Otherwise
there are $O(G^{B+1})$ edges by size. If $T^i a=T^j b$ and $T^k b=T^l c$,
use dates $i+(k-j)_+$ and $l+(j-k)_+$ to meet from $a,c$.
This uses only witness sites. If $i=j$ and $k=l$, the two
new dates equal $\max(i,k)$, so a whole synchronous run
meets at its largest date. Allow one exit per octave. Thus
the total length is $J\ll(1+\ln X)G^{B+2}=N^{o(1)}$.

For fixed terminal partner $y$ the two integer differences
have $O((1+J)^2)$ choices. Each determines the starting log
ratio to within $2J/(3y)$ and hence allows $O((1+J)U/y)$
starts per octave by spacing. Their total weight is at most
$N^{o(1)}/y^u$. A meeting in the pair would give $t(x)\le J+1$,
so both paths have yet to reach the pair there and $t(y)>N-J$.
This proves the equalities
of exponents. Enlarge $g$ to at least $\lceil\log_2(2x)\rceil^2$.
The selected starts in octave $m$ have distinct images at
$k(m+1)$ for every fixed integer $k>0$ and large $m$. Thus
L13799 gives the count $O(2^{(1-\eta)m})$ for each $0<\eta<\delta$.
A time bound $O(x^s)$ gives every order below $\eta/s$ at
weight one. Use L15027 for the converse $a\le1/b$. Multiplying
by $t^{(u-1)/s}x^{1-u}$ gives the lower bound at $u>1$.
One term gives $u/b$ as an upper bound. Hölder with fraction
$q<\eta/(\eta+u-1)$ on the series at $u$ gives $a\ge q\Theta(u)$,
since $(1-uq)/(1-q)>1-\eta$. Take limits.

For the distance assertion use the least-partner chain with
cap $r(x)$ until it reaches the pair. In octave $[U,2U)$ take
$g_0(2U)\le M\le cU^{1/(B+1)}$ with $c$ small. The same
compression bounds the cost by a constant times
$M^{B+1}+\sum_{r(x)>M}r(x)$ in the octave. Long edges pay for
runs they interrupt. Let $W$ be the octave sum in the hypothesis.
For $v\le1$ use $M=g_0(2U)$ and subadditivity. For $v>1$
take $M=\max(g_0(2U),(UW)^{1/(B+v)})$, admissible for large $U$,
and bound the sum of long edges by $2UW M^{1-v}$.
The $p$-th powers of these costs divided by $U$ sum over dyadic
$U$. Cumulate over octaves by subadditivity or, for $p>1$,
convolution with $2^{-j/p}$ for $j\ge0$.
