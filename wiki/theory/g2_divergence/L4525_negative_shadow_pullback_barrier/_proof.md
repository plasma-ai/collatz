---
name: theory/g2_divergence/L4525_negative_shadow_pullback_barrier/_proof
title: "Negative rational shadows of all-length B pullbacks"
desc: "Integrality bounds the shadow denominator; a signed-orbit product bound makes all possible smaller-height shadows finite."
tags: []
sources: []
created: 2026-10-27T09:25:00Z
updated: 2026-10-27T09:25:00Z
---

# Negative rational shadows of all-length B pullbacks

***

This proves the statement of
[[theory/g2_divergence/L4525_negative_shadow_pullback_barrier/_index|L4525]].
All valuations below are applied to nonzero rationals. A rational with
odd denominator has its usual parity in the ring of 2-adic integers.
These auxiliary rational orbits are used to constrain an operation on
one ordinary positive integer; they are not substitute input orbits.

## The common negative value

Set $x=T^{6+3k}n$ and $A=4131/2048$. The initial five odd
steps and one even step give

\[
T^6n=\frac{243n+211}{64}.
\]

A depth-two return is $R_2(x)=(9x+5)/8$, so

\[
x+5=\frac{3^{5+2k}}{2^{6+3k}}
           \left(n+\frac{59}{27}\right),\qquad
y+5=A(9/8)^k\left(n+\frac{59}{27}\right).
\tag{1}
\]

Here $y=(17x-75)/32$. The remaining input bits $11011011$
give $x\equiv251\pmod{256}$, hence $y>0$ and $d(y)=2$.
In particular, the affine target evaluated at $n_*=-59/27$ is
exactly $-5$ for every $k$.

Suppose that a literal word $w$ of length $\ell$, with $o\le5+2k$
odd steps, takes a positive integer $m$ to $y$. Inverting its affine
branches gives

\[
m=an+b,\qquad
a=A(9/8)^k\frac{2^\ell}{3^o}>0.
\tag{2}
\]

Since $o\le5+2k$, the coefficient $a$ is dyadic. Since $m,n$
are integers, $b=m-an$ is dyadic too. Apply the same inverse
branches to $-5$, and write the result as $-u=an_*+b$.
Each inverse branch keeps it below $-1$. Inverting from $-5$
only introduces powers of $3$ into the denominator, while the
expression $an_*+b$ has denominator dividing a power of $2$
times $27$. Therefore the reduced denominator of $u$ is $3^s$
for some $0\le s\le3$.

Both $y$ and $-5$ are 2-adic integers of depth two. The inverse
branches $z\mapsto2z$ and $z\mapsto(2z-1)/3$ force their
respective even and odd parities. An initial run of $r$ odd bits
in $w$ therefore gives the same source depth on both sides: if
an even bit occurs, that run determines the depth; if every bit
is odd, the depth is $\ell+2$ on both sides. Consequently

\[
r=d(m)=v_2(u-1),\qquad
u=1+\frac{2^r v}{3^s},\quad v>0\text{ odd}.
\tag{3}
\]

If $s>0$, reducedness also gives $3\nmid v$. The signed
rational shortcut map $U(z)=z/2$ on even inputs and
$U(z)=(3z-1)/2$ on odd inputs follows $w$ from $u$ to $5$.

## A lower bound independent of the inverse length

Let $L,O$ be the length and odd count until the first hit of $5$
from $u$. The subsequent signed cycle is $5,7,10$, with word
$110$. Thus

\[
\ell=L+3q,\quad o=O+2q,\quad
q\le k+(5-O)/2
\tag{4}
\]

for some integer $q\ge0$.

Among positive integer ancestors of $5$, the least is $5$:
the smaller positive integers enter the cycle of $1$. At reduced
denominator $3^j$, the least possible positive rational ancestor is
bounded below by

\[
u_j=1+4(2/3)^j.
\tag{5}
\]

Indeed, in inverse order, an even step increases a value greater than
one; an odd inverse step contracts it toward one by a factor $2/3$.
Once an odd inverse step leaves the integers, each subsequent odd
inverse step increases the denominator exponent by one. This proves
(5) by induction. In forward order, there are exactly $s$ odd
steps before the orbit becomes integral.

For an odd signed step at $z>1$, the multiplicative correction to
$3z/2$ is $f(z)=1-1/(3z)$, which increases with $z$. The product
over these first $s$ odd steps is at least

\[
\prod_{j=1}^s f(u_j)
  =(2/3)^s\frac5{u_s}.
\tag{6}
\]

In the subsequent integer segment before the first hit of $5$,
there is at most one odd state $7$, and all other odd states
are at least $9$. If this segment has $h\ge1$ odd steps, its
product of corrections is at least

\[
\frac{20}{21}\left(\frac{26}{27}\right)^{h-1}
 > (8/9)^{h/2}.
\tag{7}
\]

To check (7), divide by $(8/9)^{h/2}$: the first factor is
$10/(7\sqrt2)>1$ and each subsequent factor is
$13/(9\sqrt2)>1$. For $h=0$ the product is one.
The exact signed orbit equation and (6)--(7) imply

\[
\frac{2^L}{3^O}
 \ge \frac{u(2/3)^s}{u_s}(8/9)^{(O-s)/2}.
\tag{8}
\]

Combining (2), (4) and (8) gives $a\ge c_su$, where

\[
c_s=A\frac{(2/3)^s}{u_s}(8/9)^{(5-s)/2}.
\]

For $s=0,1,2,3$, respectively, the squares $c_s^2$ are

\[
\frac{289}{3200},\quad
\frac{2601}{30976},\quad
\frac{23409}{320000},\quad
\frac{210681}{3564544}.
\]

Each exceeds $(6/25)^2$. Thus $a>(6/25)u$, without any
bound on $\ell$, $k$ or an intermediate source height.

## Only 21 rational candidates remain

Equation (2), evaluated at $n_*$, gives

\[
\frac{m+1}{n+1}
 =\frac{a(n+59/27)-u+1}{n+1}
 >\frac{u((6/25)(n+59/27)-1)+1}{n+1}.
\]

Here $n\ge31$ and $u\ge u_3=59/27$. The expression on the
right increases with $n$, because
$1-(161/225)u<0$. At $n=31$ it equals
$1567u/7200+1/32$, which is greater than $13u/60$.
Consequently $J(m)<J(n)$ would require

\[
\left(\frac{13u}{60}\right)^9 2^{8(5-r)}<1.
\tag{9}
\]

Using $u>2^rv/27$, the left side exceeds
$(13v/1620)^9 2^{r+40}$. Exact integer comparisons give

\[
13^9 2^{63}>1620^9,\qquad
91^9 2^{40}>1620^9.
\]

Hence $r\le22$ and $v\le5$. Testing the finite box
$0\le s\le3$, $0\le r\le22$, $v\in\{1,3,5\}$,
with reducedness, (5) and (9), leaves precisely

\[
(s,v)=(2,1),\quad r=5,6,7;
\qquad
(s,v)=(3,1),\quad 5\le r\le22.
\tag{10}
\]

Their exact rational signed orbits have the following outcomes.

| Shadow denominator | Depths | Outcome |
| --- | --- | --- |
| $9$ | $5$ | First reaches $5$ with $(L,O)=(9,6)$ |
| $9$ | $6,7$ | Reaches the signed cycle with minimum $17$ |
| $27$ | $5$ | First reaches $5$ with $(L,O)=(3,3)$ |
| $27$ | $6$ | First reaches $5$ with $(L,O)=(10,7)$ |
| $27$ | $7,8$ | Reaches the signed cycle with minimum $17$ |
| $27$ | $9,10$ | Reaches the signed fixed point $1$ |
| $27$ | $11$ through $22$ | Reaches the signed cycle with minimum $17$ |

The fixed point and the whole cycle
$17,25,37,55,82,41,61,91,136,68,34$
are checked directly. The evidence replays every listed shadow,
with at most 157 steps, and rejects either an uncompleted replay or
an unexpected cycle. Thus these outcomes require no assertion about
unexamined signed orbits.

For each of the three shadows that reaches $5$, the fact that $b$
is dyadic forces $v_3(a)=3-s$: the negative valuation of $u$
cannot cancel against a dyadic $b$ in $u=59a/27-b$.
Put $\delta=3-s$. Equations (2) and (4) then force

\[
a=17\cdot3^\delta 2^\nu,\qquad
\nu=L-\frac{3O+3\delta+7}{2},\qquad
b=\frac{59a}{27}-u.
\]

The three possibilities are

| $u$ | $a$ | $b$ |
| --- | --- | --- |
| $41/9$ | $51/32$ | $-103/96$ |
| $59/27$ | $17/32$ | $-295/288$ |
| $91/27$ | $17/16$ | $-151/144$ |

None has dyadic $b$. This contradicts the integer input and output
in (2), and completes the proof.

## Scope and controls

The signed positive cycles are used as exact exclusions in an auxiliary
calculation, not as evidence of descent for the $3x-1$ map. On that
map $B$ fixes the cycle $5,7,10$. On $5x+1$, the same two-return
B slope is $-563/32$, so the positive-output construction fails.
The obstruction uses the actual positive integer $n\ge31$ and
integer $m$ to make $b$ dyadic and to compare $J$. A formal real
inverse or a changing sequence of finite lifts would not satisfy
those steps. No assertion about arbitrary H2 profiles follows from
this restricted obstruction.
