---
name: theory/g2_divergence/L13561_ceiling_three_halves_orbit_parity_floors/_proof
desc: |
  The proof of L13561. An orbit of x -> ceil(3x/2) is a walk of the
  kind of L13543 that pays exactly at its odd terms, and the same
  orbit plus one is a walk that pays exactly at its even terms. A
  cheapest walk from 1 to the start is put in front, and the floor of
  L13543 (c) for walks from 1, or the hypothesis (T) in its form for
  walks, is applied to the whole. Complete on the page apart from
  L13543 (c).
tags: []
sources: []
created: 2026-12-03T09:59:31Z
updated: 2026-12-03T09:59:31Z
---

# theory/g2_divergence/L13561_ceiling_three_halves_orbit_parity_floors/_proof

[[theory/g2_divergence/L13561_ceiling_three_halves_orbit_parity_floors/_index|..]]

This page proves
[[theory/g2_divergence/L13561_ceiling_three_halves_orbit_parity_floors/_index|L13561]].
It is author-recorded. Clause (b) uses
[[theory/g2_divergence/L13543_signed_two_order_walk_floor/_index|clause (c) of L13543 (tier 0)]],
as stated; the rest is complete on the page.

$V(x)=\lceil3x/2\rceil$ on the positive integers. A **walk** is a
finite sequence of positive integers $x_0,\dots,x_J$ with
$2x_{i+1}=3x_i+a_{i+1}$ and $|a_{i+1}|\le2$; the edge from $x_i$ to
$x_{i+1}$ is **paid** when $a_{i+1}\ne0$. $d(m)$ is the least number
of paid edges of a walk from 1 to $m$.

## 1. Clause (a)

**Every $m\ge1$ is the end of a walk from 1.** By induction on $m$;
for $m=1$ the walk has no edge. Let $m\ge2$ and let $x$ be the
integer nearest to $2m/3$. Then $a=2m-3x$ has $|a|\le1$, and
$1\le x\le(2m+1)/3<m$. So $x,m$ is an edge, and a walk from 1 to $x$
followed by it is a walk from 1 to $m$. Hence $d(m)$ is finite.

**The orbit.** For even $x$, $V(x)=3x/2$: the edge has $a=0$. For odd
$x$, $V(x)=(3x+1)/2$: the edge has $a=1$. So
$n,V(n),\dots,V^J(n)$ is a walk, and its edge from $V^i(n)$ is paid
exactly when $V^i(n)$ is odd.

**The orbit plus one.** Put $y=x+1$ and $y'=V(x)+1$. For odd $x$,
$2y'=3x+3=3y$: the edge has $a=0$. For even $x$,
$2y'=3x+2=3y-1$: the edge has $a=-1$. So
$n+1,V(n)+1,\dots,V^J(n)+1$ is a walk, and its edge from $V^i(n)+1$
is paid exactly when $V^i(n)$ is even. ∎

## 2. Clauses (b) and (c)

Let $n\ge1$ and $J\ge0$, and let $O$ and $E$ be the numbers of odd and
of even terms among $n,V(n),\dots,V^{J-1}(n)$.

Take a walk $x_0=1,\dots,x_\ell=n$ with $d(n)$ paid edges, and let the
orbit $n,V(n),\dots,V^J(n)$ follow it. By (a) the whole is a walk
from 1 with $\ell+J$ edges, of which $d(n)+O$ are paid. In the same
way a walk from 1 to $n+1$ with $d(n+1)$ paid edges, followed by the
orbit plus one, is a walk from 1 with $\ell'+J$ edges, of which
$d(n+1)+E$ are paid.

**Clause (b).** Let $J\ge1$. By L13543 (c) a walk from 1 with $J'$
edges and $k$ paid edges has
$k\ge(\max(\log_2\max(1,J')-2,0)^2-10^6)/400$, and the right side does
not decrease with $J'$. At $J'=\ell+J\ge J$ and $k=d(n)+O$ this is
the first inequality of (b), and at $J'=\ell'+J$, $k=d(n+1)+E$ the
second.

$d(1)=0$. An edge that leaves an odd $x$ has $3x+a$ even, so $a$ is
odd and the edge is paid; so $d(2)\ge1$, and the edge $1,2$, with
$a=1$, gives $d(2)=1$.

**Clause (c).** Suppose that every walk from 1 with $J'$ edges and $k$
paid edges has $J'\le H\,(k+1)$. Then
$J\le\ell+J\le H\,(d(n)+O+1)$ and $J\le\ell'+J\le H\,(d(n+1)+E+1)$,
which are the two inequalities of (c). ∎
