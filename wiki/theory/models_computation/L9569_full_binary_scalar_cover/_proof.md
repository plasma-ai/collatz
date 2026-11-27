---
name: theory/models_computation/L9569_full_binary_scalar_cover/_proof
desc: "Short lifts of a binary subset-sum cube force either geometric mass or a carry jump costing at least 2/243."
tags: []
sources: []
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:30:00Z
---

# theory/models_computation/L9569_full_binary_scalar_cover/_proof

***

Use the parameters and sets in the statement. If $p\mid u$ and $k\ge1$,
the first subset-sum increment is zero, and the other increments and interval
length are those of $(k-1,u/p)$. At $k=0$ the covering length is
$\min(1,u/R)\ge1/R>2/p$. Thus assume $k\ge1$ and $p\nmid u$.

Suppose the union fits into an arc of width $W<2/p<1/3$. Lift this arc to
a real interval. For each increment choose the representative $v_i$ of
absolute value at most $W$, obtained by comparing the empty subset with the
singleton. All subset sums then have consistent real lifts. Indeed, the
difference of the lifted points for two subsets differing by $i$ is in
$[-W,W]$ and congruent to $v_i$ modulo one, so equals $v_i$, since
$2W<1$. Thus every lifted subset point is the empty point plus the ordinary
sum of its increments. The all-positive and all-negative subsets show that
their span is $\sum_i|v_i|$. The common interval attached at each point
extends this span by $\ell$; it cannot cross the missing arc. Therefore

$$\sum_{i=0}^{k-1}|v_i|+\ell\le W<\frac2p. \tag{1}$$

All increments are nonzero, and $v_0$ is a nonzero multiple of $1/p$.
Hence $|v_0|=1/p$, and the remaining mass in (1) is less than $1/p$.
The defining congruences give integers

$$m_i=qv_i-pv_{i+1},\qquad
\frac{u}{p^k}=qv_{k-1}+n. \tag{2}$$

Here $0<u/p^k=R\ell<2R/p<1$ and $|v_{k-1}|\le1/p$,
so $n$ is zero or one. If $n=1$, either $v_{k-1}\ge0$, giving
$\ell\ge1/R$, or $\ell\ge(1-q/p)/R=1/p$. Either case contradicts
(1). Thus

$$n=0,\qquad v_{k-1}>0,\qquad \ell=qv_{k-1}/R. \tag{3}$$

At most one $m_i$ is nonzero. To prove this, each nonzero edge obeys
$q|v_i|+p|v_{i+1}|\ge1$. Two disjoint edges require mass strictly greater
than $2/p$, because their first vertices are nonzero and $q<p$. Two
adjacent edges starting after index zero require mass at least
$2/(p+q)>1/p$ on their three vertices, in addition to $|v_0|=1/p$.
For the first two edges put $b=|v_1|$. The first edge gives
$b\ge R/p^2$ and the second $|v_2|\ge(1-qb)/p$. Consequently

$$|v_0|+|v_1|+|v_2|
\ge\frac2p+\frac Rp b>\frac2p.$$

Each possibility contradicts (1). Also a nonzero $m_i$ has magnitude one,
since (1) gives $|m_i|\le p(|v_i|+|v_{i+1}|)<2$.

Put $\beta=q/p$. With no nonzero edge, (3) forces
$v_i=\beta^i/p$ for every $i$, and the total mass including $\ell$ is
$1/R>2/p$. With exactly one nonzero edge, say $j$, the final sign forces
$m_j=-1$. If $v_0=1/p$, all increments are positive and their total,
including (3), is $(pv_0-m_j)/R=2/R>2/p$. The remaining possibility is

$$v_i=-\beta^i/p\quad(i\le j),\qquad
v_{j+1}=(1-\beta^{j+1})/p,$$

followed by positive homogeneous multiples. Its total absolute mass is

$$\frac{2(1-\beta^{j+1})}{R}\ge\frac{2(1-\beta)}R=\frac2p,$$

again impossible. This proves the lower bound, including $k=1$, when
there are no edges and (3) already forces the no-jump case.

For attainment choose $u=Rq^{k-1}$. Representatives of the increments are

$$v_0=-1/p,\qquad v_i=Rq^{i-1}/p^{i+1}\quad(1\le i<k).$$

Their absolute sum is $2/p-q^{k-1}/p^k$, while
$\ell=q^{k-1}/p^k$. The whole real cube and its intervals therefore fit
in width $2/p$. Together with the lower bound this proves equality.

The argument is about the entire binary subset-sum cube. A tape constrained
by an additional arithmetic condition may visit only a proper subset, to
which (1)'s use of every positive and negative subset need not apply.
