---
name: theory/models_computation/tao_power_rate/L13908_scales_of_first_meetings
desc: |
  At a strict record, the number of unequal remaining
  times before a first meeting grows at least as fast as
  the square root of n ln ln n outside a set of lengths of
  logarithmic density zero. Small starts give a bound at
  all lengths.
tags: []
sources: []
id: L13908
statement: |
  Use positive shortcut T and odd return S. Align two
  paths u,v for n odd returns to a first equality at y,
  with distinct u departures. Call a row equal when the
  remaining shortcut times agree. Let m count unequal rows
  and r count runs of them bounded on both sides by equal
  rows before the meeting. R=max log(u_i/y) over equal rows
  including n. L=min(R,log u_0), admitting log v_0 as well
  if v departures are distinct. Logs binary except ln.
  With Evertse and Ferretti (2013), Theorem 2.3, for fixed
  0<=c<1, if L<=n^(c+o(1)), then as n grows,
  m>=((1-c)/(34 ln 2)-o(1)) ln n ln ln n, and the same
  holds for r if m<=n^(c+o(1)). There is one exceptional set
  of n of logarithmic density zero outside which, for any
  fixed C>0 and R+m<=sqrt(n)(ln n)^C,
  max_{0<=t<=r} t(R+a(m-t))+o(r(R+m)) >= b n ln ln n,
  a=log(3/2), b=(1-(log 3)/20)/34.
  For R=o(sqrt(n ln ln n)), outside the same set
  m>=(sqrt(4b/a)-o(1)) sqrt(n ln ln n).
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-16T07:13:33Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L13908_scales_of_first_meetings

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13908_scales_of_first_meetings/_proof|_proof]]: Bound the variation of the local weights and exclude the
distinguished subspace at every cut. Count disjoint
intervals at different scales or at one common scale.

***

**Suppose two paths first meet at a strict record on one path.
The number of rows with unequal remaining times is
$\gg\sqrt{n\ln\ln n}$ outside one set of lengths of
logarithmic density zero, common to all starts.**

On positive odd integers let $Sx=(3x+1)2^{-g(x)}$ with
$g(x)=\nu_2(3x+1)$. This is one odd return of
$T(2x)=x$, $T(2x+1)=3x+2$. Use binary logs except $\ln$.
Consider two paths $u_i=S^i u_0$, $v_i=S^i v_0$ which
first agree at $i=n$, at $y=u_n=v_n$. The departures
$u_0,\dots,u_{n-1}$ are required to be distinct.
The starts may vary.

Call a row $i$ equal when
$$
          \sum_{j=i}^{n-1}g(u_j)=\sum_{j=i}^{n-1}g(v_j).
$$
Let $m$ be the number of unequal rows in $[0,n)$ and $r$
the number of maximal runs of unequal rows with equal
rows on both sides strictly before $n$. Set
$$
 R=\max_{i\ \mathrm{equal},\ 0\le i\le n}\log(u_i/y),\quad
 L=\min(R,\log u_0),\quad\theta=\log 3,\quad\alpha=\theta-1.
$$
If the second departures are distinct one may also include
$\log v_0$ in the minimum. Assume the published
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_2_3|Evertse–Ferretti interval theorem]].

## Small starts or small drops

As $n\to\infty$, for each fixed $0\le c<1$,
$$
 \begin{aligned}
  L\le n^{c+o(1)}
    &\implies m\ge\left(\frac{1-c}{34\ln 2}-o(1)\right)\ln n\,\ln\ln n,\\
  L,m\le n^{c+o(1)}
    &\implies r\ge\left(\frac{1-c}{34\ln 2}-o(1)\right)\ln n\,\ln\ln n .
 \end{aligned}                                                     \tag{1}
$$
There are no exceptional lengths in (1).

## Record heights and nearby heights

Put $\xi=(1-\theta/20)/34$. There is a set $E$ of
positive integers satisfying
$\sum_{n\in E,\ n\le X}1/n=o(\ln X)$ as $X\to\infty$.
For any fixed $C>0$ along $n\to\infty$ outside $E$ one has
$$
 R+m\le\sqrt n(\ln n)^C
 \implies
 \max_{0\le t\le r}t(R+\alpha(m-t))+o(r(R+m))
                 \ge\xi n\ln\ln n.                              \tag{2}
$$
In particular if $R=o(\sqrt{n\ln\ln n})$, including at
a strict record $y$, then outside $E$
$$
                 m\ge(\sqrt{4\xi/\alpha}-o(1))\sqrt{n\ln\ln n}. \tag{3}
$$
The interval theorem gives control over the number of
exceptional scales. It provides no bound on their locations.
For a record estimate at every length with a different
arithmetic input see
[[theory/models_computation/tao_power_rate/L13906_remaining_times_at_a_first_meeting/_index|L13906]].
All these conclusions concern pairs which actually meet.

## Roadmap

The lower bounds on unequal times require a first meeting.
They do not force a meeting.
