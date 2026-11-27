---
name: theory/spine_potential/L1552_no_fixed_modulus_inverse_selector/_proof
title: Fixed-residue selectors lose the maximizing edge
desc: A positive one-run construction forces arbitrarily large clocks in the residue of 5 while its odd predecessor remains a multiple of three.
tags: []
sources: []
created: 2026-10-26T23:25:00Z
updated: 2026-10-26T23:25:00Z
---

# Fixed-residue selectors lose the maximizing edge

***

Use chronological words and the maximum in the statement. If $3\mid z$, an
odd inverse edge is impossible, and every sequence of inverse even edges
remains a multiple of three. Thus all predecessor words of $z$ are all-even,
and $\kappa(z)=1$.

For a positive word from $m$ to 5 with clock $k\ge3/2$, positive affine carry
gives $km\le5$, hence $m\in\{1,2,3\}$. The first two sources stay in the
cycle $1,2$. The third follows $3,5,8,4,2,1,2,\ldots$, so its sole hit at 5
is its first odd edge. Consequently $\kappa(5)=3/2$, uniquely attained by
that edge.

Now fix $M\ge1$. Write $M=3^v M_0$ with $3\nmid M_0$, and set
$K=\max(2,v)$. Choose $r\ge1$ with

$$
5\,2^r+1\equiv0\pmod{3^K}.                         \tag{1}
$$

Such an $r$ exists because 2 generates the units modulo $3^K$. For
completeness, $v_3(4^{3^j}-1)=j+1$ follows inductively from
$(1+3^h u)^3-1$ when $3\nmid u$. The order of 4 is therefore
$3^{K-1}$; an odd power of 2 is not 1 modulo three, so the order of 2 is
$2\cdot3^{K-1}$, the entire unit-group size. Modulo nine, (1) requires
$r=4$ modulo six, so in particular $r\ge4$.

Take arbitrarily large $p\ge K$ such that

$$
\frac{3^p}{2^{p+r}}>\frac32.                         \tag{2}
$$

Let $a$ be the least positive representative satisfying

$$
a\equiv(1+5\,2^r)3^{-p}\pmod{2^r M_0}.              \tag{3}
$$

The inverse exists since $3\nmid 2^rM_0$. This representative is odd,
positive and at most $2^rM_0$. Put

$$
m=2^p a-1,\qquad y=\frac{3^p a-1}{2^r}.             \tag{4}
$$

All $p$ initial odd steps from $m$ are actual: after $j\le p$ they have
value $3^j2^{p-j}a-1$, which is odd for $j<p$. Equation (3) makes the
next $r$ halving steps actual. Thus $1^p0^r$ is one positive integer word
from $m$ to $y$, with clock (2). This checks the entire word, not only an
endpoint congruence.

Equation (3) gives $y=5$ modulo $M_0$. Since $p\ge K$, (1) gives
$y=-2^{-r}=5$ modulo $3^K$. Hence $y=5$ modulo both $M$ and nine.
Also $y\ge(3^p-1)/2^r\to\infty$ as $p\to\infty$, with $M,r$ fixed.
Therefore (4) gives arbitrarily large endpoints in the required class and
$\kappa(y)>3/2$.

The odd immediate predecessor of every such $y$ is

$$
z=\frac{2y-1}{3}\equiv0\pmod3.
$$

It has $\kappa(z)=1$, so every head ending with that odd edge has clock at
most $3/2$. The empty word has clock one. Attainment from L1543 now forces
every maximizing word to end with the other incoming edge, the even edge
$2y\longmapsto y$.

A fixed-residue selector would have to choose the odd edge in the residue of
5 because of the endpoint 5 itself, and the even edge in the same residue
because of (4). This is the stated contradiction. It says nothing about a
selector allowed to distinguish individual values in that residue.
