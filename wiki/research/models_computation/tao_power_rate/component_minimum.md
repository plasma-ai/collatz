---
name: research/models_computation/tao_power_rate/component_minimum
title: The fewest odd steps in a component
desc: The least member coprime to three determines the minimum odd count in each sufficiently high dyadic interval. A bound on arithmetic progressions measures how rarely a unit fails to save one odd step.
tags: []
sources: []
created: 2026-12-16T00:08:41Z
updated: 2026-12-16T00:08:41Z
---

# The fewest odd steps in a component

***

In a dyadic interval $(2^K,2^{K+1}]$, count the odd steps of each
start through time $K$. How small can the count be if the start
must belong to a specified component? The least member coprime to
three determines the answer. The resulting test for convergence
has few failures on every long progression of odd stride. The bound
still permits a single failure in a component.

This is an elementary research argument. A second reader checked
the proofs and repeated the finite descent calculation. The open
step concerns the least member itself.

## The minimum

Use the shortcut map $T(2v)=v$, $T(2v+1)=3v+2$. Write $J_t(x)$
for the number of odd inputs at dates $0,\ldots,t-1$. Two positive
integers belong to the same component if their paths meet, possibly
at different dates. This is an equivalence relation since after a
meeting the paths agree up to a time shift.

Here a unit is a positive integer coprime to three, even or odd.
Each component $C$ has a least unit $u$. Every positive path has
an odd step, which lands at a unit, and units stay units. Also
$u$ is odd, since an even unit halves to a smaller unit. Put
$$
 I_K=(2^K,2^{K+1}]\cap\mathbb N,\qquad
 m(x)=\min\{j\ge0:x\le2\cdot3^j\},\qquad M=m(u).
$$
For nonnegative integers $h,K$ with $K\ge4h$,
$$
 \exists y\in C\cap I_K,\ J_K(y)\le h
 \quad\Longleftrightarrow\quad u\le2\cdot3^h.                  \tag{1}
$$
In particular $\min_{y\in C\cap I_K}J_K(y)=M$ for $K\ge4M$.

The forward implication works at any $K$. At date $i\le K$ the
value is at most $2^{K+1-i}3^{J_i(y)}$. This holds at $i=0$.
The bound before each step is even, so an odd input falls short
by at least one, absorbing the added one. The endpoint is a unit
if there was an odd step. With no odd step it equals two, since
it is an integer in $(1,2]$. This proves the lower bound.

Conversely, if $u=1$, take $y=2^{K+1}$. Otherwise work backward
from $v=u$. Choose $q\in\{1,2\}$ with $2^qv\equiv1\pmod3$.
If $2^qv\equiv1\pmod9$, increase $q$ by two, making that residue
four. Then $(2^qv-1)/3$ is an odd unit greater than one, reaching
$v$ in $q\le4$ steps with one odd input. Use it as the next $v$.
After $h$ such choices the resulting $w$ reaches $u$ in $D\le4h$
steps with $h$ odd inputs, and
$$
                 3^h w\le2^D u\le2^{D+1}3^h.
$$
For $h=0$ use $D=0$ and $w=u$. Choose $0\le j\le D$ with $w\in I_j$.
Then $y=2^{K-j}w$ belongs to $C\cap I_K$ and
$J_K(y)=J_j(w)\le h$. The meeting with $u$ can come after date $K$.

## Saving an odd step

Say that $x\in C$ saves $r$ steps, for an integer $r\ge0$, if
at $K=4m(x)$ some $y\in C\cap I_K$ satisfies
$J_K(y)\le(m(x)-r)_+$, where $s_+=\max(s,0)$. By (1) this means
$$
               u\le B_r(x)=2\cdot3^{(m(x)-r)_+}.
$$
The same test works at any larger $K$. Every unit saves zero.
In the component of one every member saves every $r$. In any other
component $M\ge1$, and its units failing to save one are precisely
those in $(2\cdot3^{M-1},2\cdot3^M]$, including $u$. Hence all
positive starts reach one if and only if every odd unit above two
saves one. Combining an odd step with its forced halving does not
change visits to one.

Let $a,d,n,r$ be nonnegative integers and $b$ any positive odd integer.
Set $X_i=a+2^dbi$ for $0\le i<2^n$, and let $F$ count the indices
where $X_i$ is a unit failing to save $r$ in its own component.
For parity calculations set $T(0)=0$. Put $z=26/15$. Then
$$
          F(\sqrt2)^{d+n}\le(\sqrt3)^r z^{J_d(a)}(1+z)^n.       \tag{2}
$$
In particular when $d=0$ and $r=1$,
$$
           F/2^n\le\sqrt3(29/30)^n,
$$
since $41^2<2\cdot29^2$. The denominator counts **all** indices,
including nonunits. The odd stride can be divisible by three.

The finite input is convergence through 512. For each integer
$3\le v\le512$ start at $w=v$ and repeat $w\gets T(w)$ until
$w<v$, checking that this takes at most 128 steps. The largest
first descent time is 59, attained at 27. Induction from one and
two gives the assertion.

For a failing unit $x$, every $v=T^t x$ exceeds both 512 and
$B_r(x)\ge x/3^r$. At odd $v$ we have $2T(v)=3v+1\le z^2v$
since $z^2=3+1/225$. At even $v$, $2T(v)=v$. Multiplication gives
$$
       2^tT^t x\le z^{2J_t(x)}x,\qquad
       (\sqrt2)^t<(\sqrt3)^r z^{J_t(x)}.
$$
Sum at $t=d+n$ over failures and enlarge the right side to all
indices. The sum of $z^{J_{d+n}(X_i)}$ equals $z^{J_d(a)}(1+z)^n$.
Indeed, for $n>0$, pair $i<2^{n-1}$ with $i+2^{n-1}$. Their inputs
differ by $2^{d+n-1}b$. Until the last departure the parities agree,
as every step halves the difference and odd steps also triple it.
At the last departure the difference is odd, so the last bits are
opposite. This gives the factor $1+z$ and reduces $n$ by one.
For $n=0$ the sum is $z^{J_d(a)}$.

## When can a progression exceed the bound?

Fix an odd unit $x>512$ in $C$ and put $B=B_1(x)$. In the same
progression take $a>x$ and $n>0$. Count in $N$ only the units
$X_i\in C$ with $X_i\le3^rB$. If $x$ fails to save one, then
$B_r(X_i)\le B<u$, so each counted term fails to save $r$.
Thus (2) holds with $N$ in place of $F$.

In fact the exact threshold for strict excess is
$$
 \begin{aligned}
 &\exists a,b,d,n,r\text{ as above with }
 N(\sqrt2)^{d+n}>(\sqrt3)^r z^{J_d(a)}(1+z)^n\\
 &\hspace{40mm}\Longleftrightarrow\quad u<(30/41)^2B.          \tag{3}
 \end{aligned}
$$

Suppose $u\ge(30/41)^2B$. Since $B\ge486$, we have $u>225$.
Every counted path stays at least $u$, so the same product bound
applies. In one pair let $j$ be the common odd count before the last
departure and $c$ the number counted. If $c=2$, use the member whose
last bit is even. If $c=1$, allow one extra odd step. From
$X_i\le3^rB$, $T^{d+n}X_i\ge u$ and $z<2$ we get
$$
         c(\sqrt2)^{d+n}\le2z^j(\sqrt3)^r\sqrt{B/u}.
$$
Summing over pairs uses $\sum z^j=z^{J_d(a)}(1+z)^{n-1}$.
The factor $2\sqrt{B/u}\le41/15=1+z$ precludes strict excess.

Conversely if $u<(30/41)^2B$, choose arbitrarily large $d,r$ with
$$
               (41/30)^2<2^{d+1}/3^r<B/u .
$$
Such choices exist by density modulo one of multiples of the
irrational $\log_2 3$. Take $a=2^d u>x$, $b=u$ and $n=1$.
Both $a$ and $2a$ are counted by the upper inequality,
$J_d(a)=0$, and the lower inequality gives strict excess.
This proves (3).

If all positive starts reach one, $u=1$ gives strict excess for
every such $x$. Conversely, in any component missing one, its least
unit exceeds 512 and fails to save one. Thus requiring an excess
for every such $x$ is equivalent to convergence. The progression
bound leaves open how to force a unit below the first occupied
interval of a hypothetical component missing one.
