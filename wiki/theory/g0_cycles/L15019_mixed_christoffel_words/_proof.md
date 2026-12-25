---
name: theory/g0_cycles/L15019_mixed_christoffel_words/_proof
desc: |
  An error across a join comes from just one end. A forced
  rise or fall excludes an integral return. The contraction
  at each boundary bounds the height of the rational cycle.
tags: []
sources: []
created: 2026-12-24T16:36:45Z
updated: 2026-12-24T16:36:45Z
---

# theory/g0_cycles/L15019_mixed_christoffel_words/_proof

***

For [[theory/g0_cycles/L15019_mixed_christoffel_words/_index|L15019]]
use $k(v)$ for the number of ones in $v$, and put
$$
 N(v)=\sum_{i:v_i=1}2^i3^{\sum_{j>i}v_j},\qquad
 D(v)=2^{|v|}-3^{k(v)}.
$$
Composing the branches gives the return $x=N(v)/D(v)$.
Each rotation has numerator of the parity of its first bit,
and applying the affine step rotates the word. The reduced
denominator is therefore unchanged, since powers of two do not
change an odd denominator. For a product using both bits the
numerator is positive and the denominator prime to six.
Negation preserves the bits.

## Excursions

Here is the signed argument of
[[../library/subbarao_2026_same_side_christoffel_words/theorem_4_1|Subbarao, Theorem 4.1]].
The score of $t$ steps with $j$ odd departures is $j-t\lambda$.
Choose the least signed site $x=\sigma a$ on a nonzero integer
cycle, with $\sigma=\pm1$ and $a>0$. A lap has score of sign
$-\sigma$ by the return equation. Suppose no segment has score
times $\sigma$ greater than one.

Put $x_t=T^t x$ and let $J_t$ count odd departures before time
$t$. Write $s_t=J_t-t\lambda$, and let $i$ be the first positive
time with $\sigma s_i<0$. Then $i$ is at most one lap. For $0<j<i$
the count $J_j$ is the ceiling of $\lambda j$ on the positive side
and the floor on the negative side, since $0<\sigma s_j<1$.
The last bit is zero or one, respectively, and $m=J_i$ uses the
opposite rounding. Dividing the recurrence by the multiplier gives
$$
 x_t=3^{s_t}(x+A_t),\qquad A_t=\tfrac13\sum_{j<t,\ x_j\ {\rm odd}}3^{-s_j}.
$$
For $0<t\le i$ we have $0\le A_t<t$. For $t<i$,
$|x_t|<3a+3i$. With $u$ the first $i$ bits and $d=x_i-x$,
$$
        0\le d\le A_i<i,\qquad |D(u)|a=N(u)-2^i d.
$$
On the negative side this uses $x+A_i<0$ and $3^{s_i}>1$.

For $1\le i<32$ take $J_0=0$ and find the ceiling for $j>0$
as the least $h$ with $3^h>2^j$. The floor is one less.
Keep only counts yielding the required last bit. For
$d=0,\ldots,i-1$ keep each positive integer quotient
$(N(u)-2^i d)/|D(u)|$. The triples $(x,i,d)$ are
$$
 (1,2,0),\ (-1,1,0),\ (-10,3,0),\ (-2,3,1),\ (-14,11,4).
$$
The last two starts reach $-1$ and $-7$ in one step and never
return. The others give the exceptional cycles.

For $i\ge32$ put $r=\lfloor(i-2)/2\rfloor$. Rounding multiples
of a slope gives at most $r+1$ different length-$r$ factors.
Their prefix counts depend on a single phase. Each changes at
most once on a phase interval of length one, with consistent
endpoint conventions. The first $i-1$ letters have $i-r>r+1$
positions. Equal factors begin at distinct sites congruent
modulo $2^r$ by the affine formula. The sites have one sign, so
$$
 12i^2+3i<2^r<3a+3i,\qquad a>4i^2.
$$
Check the first inequality at $32,33$ and increase $i$ by two,
using $(1+2/i)^2<2$.

Starting from $x_i$ there is no crossing within the next
$l=\lceil\log_2 i\rceil$ steps. Otherwise at its first occurrence
$t\le l$ the multiplier $R$ satisfies $|1-R|\ge2^{-t}$ and
$R(x+d+B)\ge x$ with $0\le B<t$. Thus
$a\le R(d+B)/|1-R|<(2i+1)(i+l)<4i^2$.
The length-$l$ prefixes from $x$ and $x_i$ therefore agree.
Hence $2^l\mid d$, forcing $d=0$.

Now $|m-i\lambda|\le i/((a-i)\ln3)<1/i$. For $0<j<i$ the
distance between $\lambda j$ and $jm/i$ is less than the grid
spacing $1/i$. Thus $J_j$ equals $\lfloor jm/i\rfloor+1$ on
the positive side and $\lceil jm/i\rceil-1$ on the negative.
Take $v$ with the same rational rounding without the shifts.
Only the end bits are exchanged. Rotating each word left by one
gives a common prefix and endings $01,10$, so the numerators
differ by $2^{i-2}$.

If $m,i$ are coprime, rotating $v$ left by $t$ with
$tm\equiv-\sigma\bmod i$ gives $u$ by shifting the phase.
Both rotated numerators are divisible by $D(u)$. Its magnitude
exceeds one. Equality $D(u)=1$ is impossible modulo eight, and
$D(u)=-1$ forces even $m$ with $(3^{m/2}-1)(3^{m/2}+1)=2^i$,
hence $i=3$. If $g=\gcd(i,m)>1$, the rotation of $v$ consists of
$g$ copies. Composition makes its numerator divisible by the odd
integer $D(u)/(2^{i/g}-3^{m/g})>1$, which also divides the other
numerator. Both cases contradict the power-of-two difference.

For the [[../library/subbarao_2026_same_side_christoffel_words/corollary_4_2|finite observation bound]]
take $a\ge15$, $r_0=\lceil\log_2(4a)\rceil$ and $H=2r_0+2$.
If no repeat, smaller site or excursion occurs, the first crossing
is forced by $H$. Otherwise the first $H$ letters have more than
$r_0+1$ positions for length $r_0$ factors, with magnitudes below
$3a+H<4a$ since $A_t\le t/3$ on the positive side. Equal factors
would force equal sites. The table excludes a small crossing and
the restart forces a repeat by $H+\lceil\log_2 H\rceil$.

## Across joins

By the [[../library/subbarao_2026_same_side_christoffel_words/lemma_3_1|one-sided rounding argument]],
a factor of length $r$ has at most $\lceil r\lambda\rceil$ ones
below the critical slope and at least $\lfloor r\lambda\rfloor$
above it. In a single block take a difference of floor counts or
ceiling counts. Across a join a lower suffix rounds up, a lower
prefix down, and complete blocks are exact. Reverse the two
roundings for upper words. The bound excludes the required
excursion on either side.

It remains to exclude the three exceptions. The average slope
is strictly between the extreme slopes. This rules out the constant
word. An alternating word would need a block of slope between
$1/2$ and $\lambda$, forcing $11$. The three-cycle would need a
block between $\lambda$ and $2/3$, forcing $010$ at the start of
a lower or end of an upper block. This proves $q\ge5$.

## The rational grid

Let $Z$ be the largest magnitude at a block boundary. Read
positive cycles forward and negative cycles backward on the
prescribed branches. A block of length $l$ with $k$ ones acts
on magnitudes by $z\mapsto(1-\eta)z+c$, with
$$
 Q=\max(2^l,3^k),\quad c=N(v)/Q,\qquad
 \eta=|D(v)|/Q=1-3^{-|k-l\lambda|}.
$$
Every subfactor has multiplier below three in the chosen order.
Each step adds at most $1/2$. Thus $c\le2L$ and every site has
magnitude at most $3Z+2L$. For lower blocks a forward prefix
below the critical slope has multiplier at most one, as does
a reversed suffix above it. The height bound becomes $Z+2L$.
For upper blocks, every suffix in the chosen order has multiplier
at most one, giving $c\le L/2$ on complete blocks.

Set $B=2L$ for lower words and $B=L/2$ for upper. The update
into $Z$ gives $Z\le B/\min\eta$. The estimate on two logarithms
gives $\min\eta\gg L^{-4.12}$, hence height $O(L^{5.12})$.
A longest block has no proper nonempty border because a prefix
and suffix of equal proper length have different counts by
coprimality. Thus its first $L$ sites are distinct. A repetition
would give the whole orbit a period smaller than $L$. For
$L\ge3$, among $L-r+1>r+1$ factors with $r=\lfloor(L-1)/2\rfloor$
two agree. Their starts differ by at least $2^r/q$ by the affine
formula. This proves the asymptotic estimate.

For the elementary bound call a block exceptional if
$\eta<1/(3qL)$. It then has $|l\ln2-k\ln3|<1/(2L)$ since
$-\ln(1-\eta)\le\eta/(1-\eta)$. Two such slopes would have
absolute determinant less than $1/\ln3$, so there is at most
one exceptional word. It has an extreme slope since its
distance from $\lambda$ is below $1/(2lL)$ and every other
slope differs by at least $1/(lL)$.

Two consecutive copies of this block would have entry magnitudes
differing by at most $\max(c,\eta Z)\le B$. Equality of the
entries would impose the extreme slope on the entire orbit.
Unequal entries differ by at least $Q/q>3L$. Indeed, clearing
$q$, the differences at the two forward ends satisfy
$3^k\Delta_{\rm start}=2^l\Delta_{\rm end}$, giving the required
divisibility at the chosen entry. This is impossible.

The last two updates into $Z$ therefore give
$Z\le(1-1/(3qL))Z+2B$, hence $Z\le6qLB$. The two interior
bounds give height at most $12qL^2+2L$ in either orientation.
The repeated factors now imply $2^r\le14q^2L^2$.
For $L\le2$ the stated estimates are immediate.
