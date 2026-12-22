---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/headers
title: "Completing inverse words and checking their expansion"
desc: |
  Header coverage for 1 through 22 odd inversions and the integer tests
  for the binomial profiles of the 342 policies.
tags: []
sources: []
created: 2026-12-20T04:11:06Z
updated: 2026-12-20T04:11:06Z
---

# Completing inverse words and checking their expansion

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

For a positive unit $x$, length $d$ and prescribed final digit $y$,
take a numerator $N=\sum_{i=1}^q3^{q-i}2^{b_i}$ with
$0\le b_1<\cdots<b_q<d$. If $2^d x-N\equiv3^qy\bmod 3^{q+1}$,
the integer $(2^d x-N)/3^q$ is reached by genuine inverse shortcuts.
Double $d-1-b_q$ times, then apply $z\mapsto(2z-1)/3$. Reduction
modulo three ensures integrality, hence positivity and odd parity.
Subtracting the top term and dividing by three leaves the same
numerator equation for the remaining marks. Finish by doubling when
no marks remain. Conversely each word has this form by substitution.

## Widths for the high marks

A row uses $d$ inverse shortcuts with exactly $q$ odd inversions.
Of these, $k$ marks can be placed freely in positions $0,\ldots,d-h-1$.
The remaining $m=q-k$ marks in the last $h$ positions must make the
word integral with a prescribed outgoing unit trit. The incoming and
outgoing unit trits may each be either 1 or 2.

Let $H(q,m)$ be the least width $h$ for which
$$
 L=\sum_{i=1}^m3^{m-i}2^{b_i},\qquad
     0\le b_1<\cdots<b_m<h,
$$
covers every unit modulo $P=3^{q+1}$. The [table](evidence/assets/headers.txt) gives
$q$ followed by $H(q,1),\ldots,H(q,q)$, with 133 meaning no coverage
through width 132. The [policy check](evidence/util/policies.py) uses
$$
 r(q,h)=\max\{r:0\le r<q,\ \max_{q-r\le m\le q}H(q,m)\le h\},
$$
using $-1$ for an empty set. The inner maximum matters.
For example $H(14,13)=33$ but $H(14,14)=34$.

To see why this suffices, let $z$ be the input slice modulo $P$, with
$3\nmid z$, and $y$ the desired output trit. If the low marks contribute
$C=\sum_{i=1}^k 3^{q-i}2^{a_i}$, solve
$$
 2^{d-h}L\equiv 2^d z-C-3^q y\pmod P .
$$
For $0\le k\le r(q,h)$ the right side is a unit, since $k<q$.
Coverage gives a solution for every placement of the $k$ low marks.
The inverse word identity above then gives a legal word. The table only addresses this local condition.
Each application still needs its carry and entropy estimates.

## Finite check

The [replay](evidence/util/headers.cpp) scans positions $b=131,\ldots,0$ in that order.
After processing $b$, let $F_m$ be the set of all $m$-mark numerators
using positions from $b$ to 131. These are the numerators for width
$h=132-b$ multiplied by $2^b$, a permutation of the units. Thus it
suffices to check when $F_m$ first covers all units.

For $q\le18$ take $K=1$ and otherwise take $K=5$. Split the calculation
by $a=L\bmod D$ where $D=3^K$ and $3\nmid a$. Within each class store
$(L-a)/D$ as a bit index modulo $M=P/D$. Before inserting the new
$K$-mark numerators, update $m=q,\ldots,K+1$ in descending order by
$$
 F_m\ \gets\ F_m\cup(F_{m-1}+3^{m-1}2^b)\pmod P.
$$
Indeed a word using the new position $b$ has this position as its
*smallest* mark. The shift preserves $a$ and rotates the class bitset by
$3^{m-1-K}2^b$ modulo $M$. The function that adds the rotation combines
a left shift by the offset with a right shift by its complement in $M$.
The last word has zero padding. Once a class is full it stays full, and
a full class of $F_{m-1}$ forces that class of $F_m$ to fill on the next
iteration. The output is the maximum of these first full widths over
all unit classes.

For $K=1$ the new numerator is $2^b$. For $K=5$ enumerate positions
$b<i<j<k$ and find the last position $\ell>k$ by
$$
 2^\ell\equiv a-81\cdot2^b-27\cdot2^i-9\cdot2^j-3\cdot2^k\pmod{243}.
$$
The replay checks that the 132 powers are distinct modulo 243,
so this lookup is exhaustive. For $q\ge19$ no $m\le5$ can cover
all units because $\binom{132}{5}=309319296<2\cdot3^{19}$.
Thus the 133 entries for those $m$ need no bit count.

The largest rotation modulus is $3^{18}$ and $3M<2^{31}$.
The powers of two are reduced modulo $P$ before the five-mark sum,
which is less than $121\cdot 3^{23}<2^{64}$.

## Checking the weighted profiles

Let $d$ be the duration, $h$ the number of positions reserved for a
header, $m=d-h$, and $B=2^m$. For $i\ge0$ put
$$
       P_i=\sum_{j=0}^{\min(i,m)}\binom{m}{j}.
$$
Let $F_r$ be linear between adjacent points $(P_i/B,P_{i+r}/B)$, with
$F_r(0)=0$. The [binary expansion bound](inputs.md)
gives image density at least $F_r(p)$ for a set of density $p$ and
a relation allowing up to $r$ low marks. For the full table, take
$r_0=0$. For $1\le q\le22$, $r_q$ is the largest $r<q$ for which
[the header table](evidence/assets/headers.txt) gives coverage in at most $h$
positions **for each** number of high marks from $q-r$ through $q$.
This permits any choice of at most $r$ low marks.

For $0<\beta=t/n<1$ and a positive integer $K$ the policy needs
$$
              \sum_q a_q F_{r_q}(p)\ \ge\
              p\,\min(p^{-\beta}, 2^{K\beta})
              \qquad(1/B\le p\le1).
$$
This covers every nonempty subset of the cube. For the empty set
both sides are zero with the continuous endpoint convention.
If $K\ge m$ this is the full power bound.

## Integer check

Each line of [the policy table](evidence/assets/policies.txt) contains $d,h,K,t,n,56$ followed by the integers
$A_q=2^{56}a_q$ for $q=0,\ldots,22$.
Set $W=2^{56}$ and $x=Bp$. On the segment from $P_i$ to $P_{i+1}$,
let $Y(x)$ interpolate $\sum_q A_q P_{i+r_q}$ and
$\sum_q A_q P_{i+1+r_q}$. With $C=\max(1,2^{m-K})$ we check
$$
             Y(x)\ \ge\ W x (B/\max(x,C))^{t/n}.
$$

Write $Y(x)=(I+b x)/a$ where $a$ is the segment length and $b$
the difference of the endpoint values. Check both endpoints and $C$
if interior. This suffices for the linear region $x\le C$. On the
power region the ratio of the required lower bound to $Y(x)$ has
derivative of the sign of $(n-t)I-t b x$. If $b>0$, the only other
point needed is $x=(n-t)I/(tb)$ when interior to this region.
All tested arguments are rational. Raise the comparison to the
$n$th power and clear denominators. The checker sometimes proves
both ends lie above the tangent to the full power at $B$, which
suffices for the entire segment by concavity. It also tries rounding
integer bases outwards to 44 leading bits before using full integers.
